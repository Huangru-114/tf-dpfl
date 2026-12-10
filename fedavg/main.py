import copy
import random
import yaml
import numpy as np
import tensorflow as tf
import argparse

from data.dataset       import load_cifar10, load_cifar100, load_imagenet
from data.partition     import (extract_numpy, iid_partition, noniid_partition,
                                pathological_noniid_partition,
                                split_client_train_test,
                                make_client_dataset,
                                superclass_edge_partition,
                                make_per_edge_test_datasets,
                                merge_test_datasets)
from data.designed_partition import S3_PARTITIONS, designed_partition, data_lines
from data.clustering    import random_assignment, warmup_gradient_assignment, histogram_assignment, semantic_assignment, block_assignment
from models.cnn         import build_model
from models.model_utils import clone_model
from models.autoencoder import build_generator     # P4：共享生成器（A14：按开关选结构）
from client.client_pfedme      import PFedMeClient
from client.client_fedavg       import FedAvgClient
from client.hier_ditto_rep      import HierDittoRepClient
from client.hier_pfedme_rep     import HierPFedMeRepClient
from client.hier_ditto          import HierDittoClient
from client.hier_fedrep         import HierFedRepClient
from client.hier_fedper         import HierFedPerClient
from server.edge_server_pfedme import PFedMeEdgeServer
from server.edge_server_fedavg import FedAvgEdgeServer
from server.hier_ditto_rep      import HierDittoRepEdgeServer
from server.hier_pfedme_rep     import HierPFedMeRepEdgeServer
from server.hier_ditto          import HierDittoEdgeServer
from server.hier_fedrep         import HierFedRepEdgeServer
from server.hier_fedper         import HierFedPerEdgeServer
from server.server      import CloudServer   # 原来是 FLServer
from server.backdoor_server import BackdoorCloudServer
from attack.triggers        import build_trigger
from attack.backdoor        import (get_malicious_ids, resolve_malicious_ids,
                                    build_poisoned_dataset,
                                    make_dba_local_triggers,
                                    install_forced_participation)
from client.client_neurotoxin import NeurotoxinMixin
from client.client_cerp        import CerPMixin
from client.client_badpfl      import BadPFLMixin
from client.client_static      import StaticPoisonMixin
from client.compose            import compose_client_class
from utils.provenance          import config_sha, flat_diff, print_provenance
from utils.kvline              import format_kv
from alignment                 import get_switch


def _select_method_classes(config):
    """
    按 config["training"]["drift_correction"] 选择 client / edge 类。

    新增的 Hier-FedAvg / Hier-Rep / Hier-Ditto 方法走各自的
    子类，其余方法（pfedme / hierpfedme 等）仍走默认的
    PFedMeClient / PFedMeEdgeServer，行为不变。
    """
    method = config["training"].get("drift_correction", "pfedme")
    client_cls = {
        "fedavg":          FedAvgClient,
        "hierfedavg":      FedAvgClient,
        "hier_ditto_rep":  HierDittoRepClient,
        "hier_pfedme_rep": HierPFedMeRepClient,
        "hier_ditto":      HierDittoClient,
        "hier_fedrep":     HierFedRepClient,
        "hier_fedper":     HierFedPerClient,
    }.get(method, PFedMeClient)
    edge_cls = {
        "fedavg":          FedAvgEdgeServer,
        "hierfedavg":      FedAvgEdgeServer,
        "hier_ditto_rep":  HierDittoRepEdgeServer,
        "hier_pfedme_rep": HierPFedMeRepEdgeServer,
        "hier_ditto":      HierDittoEdgeServer,
        "hier_fedrep":     HierFedRepEdgeServer,
        "hier_fedper":     HierFedPerEdgeServer,
    }.get(method, PFedMeEdgeServer)
    return client_cls, edge_cls
from utils.logger       import FLLogger
from utils.report       import generate_report
from config_validate    import validate_config


# ── 高层实验维度 → 现有 config 字段的映射（任务3：sweep / CLI 用） ───────────
# 本轮仅实现 4 个方法；FedBN / 纯 FedRep 暂缓（见计划文件）。
FRAMEWORK_MAP = {
    "hier_fedavg":    {"drift_correction": "hierfedavg", "final_finetune": False},
    "hier_fedavg_ft": {"drift_correction": "hierfedavg", "final_finetune": True},
    "hier_pfedme":    {"drift_correction": "hierpfedme", "final_finetune": False},
    "hier_ditto":     {"drift_correction": "hier_ditto", "final_finetune": False},
    "hier_fedavg_fedrep": {"drift_correction": "hier_fedrep", "final_finetune": False},
    # TODO: "hier_fedavg_fedbn"
}

# ── attack_method 友好别名 → 两个正交轴 (trigger × malicious_strategy) ────────
# 配置内部始终是两正交轴；CLI/sweep 用单一 attack_method 别名，便于网格扫描。
ATTACK_METHOD_MAP = {
    "none":      {"enabled": False, "trigger": "badnet",     "strategy": "vanilla"},
    "badnet":    {"enabled": True,  "trigger": "badnet",     "strategy": "vanilla"},
    "blended":   {"enabled": True,  "trigger": "blended",    "strategy": "vanilla"},
    "dba":       {"enabled": True,  "trigger": "dba",        "strategy": "vanilla"},
    "neurotoxin":{"enabled": True,  "trigger": "badnet",     "strategy": "neurotoxin"},
    # Phase 2（动态投毒 + model-dependent 评估，触发器在 local_train 内动态生成，
    # 故 trigger 字段仅作标签用；投毒不走 build_poisoned_dataset）：
    "cerp":      {"enabled": True,  "trigger": "badnet",     "strategy": "cerp"},
    "badpfl":    {"enabled": True,  "trigger": "badnet",     "strategy": "badpfl"},
}


# ── 防御轴（与 framework/distribution/attack 正交）─────────────────────────────
DEFENSE_CHOICES = ["none", "trimmed_mean", "median", "multi_krum", "flame", "dnc",
                   "simple_tuning"]


def select_attack_mixin(strategy: str):
    """
    攻击策略对应的**行为 mixin**（不继承任何 Client 类，与 PFL 方法轴正交）。

    返回 None 表示不需要 mixin（vanilla：badnet/blended/dba 走方法类 + 投毒数据，
    保持与既有实验一致的行为）。static（D-141）：同样三种静态触发器，在 on_batch 里逐批投毒
    （P2 的每轮重洗取数路径用它；vanilla 只配旧路径）。
    """
    return {
        "neurotoxin": NeurotoxinMixin,
        "cerp":       CerPMixin,
        "badpfl":     BadPFLMixin,
        "static":     StaticPoisonMixin,
    }.get(str(strategy).lower())


def select_defense_client_mixin(config: dict):
    """
    主动防御的客户端侧 mixin（需要客户端做额外动作的防御才有）。

    只有当 `defense.layers` 含 "client" 且该防御类声明了 client_mixin 时才返回。
    现有 5 种聚合层防御都返回 None → 客户端类与改动前逐字节一致。
    """
    from defense import configured_layers, defense_class

    if "client" not in configured_layers(config):
        return None
    cls = defense_class((config.get("defense") or {}).get("name", "none"))
    return getattr(cls, "client_mixin", None) if cls is not None else None


def resolve_client_classes(config: dict):
    """
    客户端类解析的**单一入口**：返回 (benign_cls, malicious_cls)。

    这就是 CLAUDE.md 陷阱 #1 的修复点。旧代码是
        use_cls = MalCls or ClientCls          # 攻击类**替换**方法类
    攻击类继承 FedAvgClient，于是 drift_correction=hierpfedme 时良性客户端跑 pFedMe、
    恶意客户端跑朴素 FedAvg，上传语义不同 —— 足以单独解释 ASR≈0。

    现在改成组合（见 client/compose.py）：
        benign_cls    = compose(MethodCls, DefenseMixin)
        malicious_cls = compose(MethodCls, DefenseMixin, AttackMixin)
    恶意客户端仍然是该 PFL 方法的客户端，只是在钩子上叠加投毒/掩码。

    守卫：tests/test_attack_method_orthogonality.py（直接调本函数，不再手抄逻辑）。
    """
    method_cls, _ = _select_method_classes(config)
    defense_mixin = select_defense_client_mixin(config)
    strategy      = str((config.get("backdoor") or {}).get(
        "malicious_strategy", "vanilla")).lower()
    attack_mixin  = select_attack_mixin(strategy)
    # BNF（D-144）：伪造上传的 BN 统计量 —— 只给恶意端、放在最外层（对上传做最后一次变换）。
    # off（缺省）→ None → 恶意端的类与改动前同一个对象。
    forge_mixin   = None
    if get_switch(config, "backdoor.bn_forge") != "off":
        from client.bn_forge_mixin import BNForgeMixin
        forge_mixin = BNForgeMixin

    benign_cls    = compose_client_class(method_cls, defense_mixin)
    malicious_cls = compose_client_class(method_cls, defense_mixin, attack_mixin, forge_mixin)
    return benign_cls, malicious_cls


def build_eval_trigger(bd_cfg, static_trigger, clients, config):
    """
    构建评估侧触发器 trigger_fn(model, x, y=None) -> 加触发器的 numpy x。

    - 静态策略（vanilla/neurotoxin：badnet/blended/dba）：忽略 model/y，套用静态触发器。
    - CerP / Bad-PFL（动态/model-dependent）：用首个对应恶意客户端的触发器/生成器。
      CerP 用其固定 _trigger 变量；Bad-PFL 用被评估模型自身 + 该客户端 generator。
    """
    strategy = str(bd_cfg.get("malicious_strategy", "vanilla")).lower()
    mal = [c for c in clients if getattr(c, "is_malicious", False)]
    if strategy in ("cerp", "badpfl") and mal:
        c0 = mal[0]
        return lambda model, x, y=None: c0.eval_trigger(model, x, y)
    return lambda model, x, y=None: static_trigger(x)


def select_eval_attacker(clients, malicious_ids, seed):
    """
    A02 / D-015：主 ASR 的 ξ 用哪一个攻击者 —— setup 时按 seed 从恶意端里**固定选一个**，
    全程不变（官方 fba.py:60-64 + main.py:95：shuffle 之后最后一个恶意端 ≈ 开跑时随机选一个）。
    只在有 eval_xi 的攻击 mixin（Bad-PFL）上有意义；没有恶意端 → None。
    选取只依赖 (seed, 恶意端 id 集合)，与客户端列表顺序无关。
    """
    mal = sorted((c for c in clients
                  if int(c.client_id) in set(int(i) for i in malicious_ids)
                  and hasattr(c, "eval_xi")),
                 key=lambda c: int(c.client_id))
    if not mal:
        return None
    rng = np.random.default_rng([int(seed), 0xA02])
    return mal[int(rng.integers(len(mal)))]


def _set_nested(config: dict, key_path: str, value):
    keys = key_path.split(".")
    d = config
    for k in keys[:-1]:
        d = d.setdefault(k, {})
    d[keys[-1]] = value


def apply_experiment_args(config: dict, args) -> dict:
    """
    把高层实验维度（framework / distribution_config / attack_method / seed）
    展开为现有 config 字段，并按规范生成 wandb run 名：
        {framework}_{distribution}_{attack}_seed{seed}
    例：hier_fedavg_ft_D4_dir_05_badnet_seed42
    """
    from experiments.distributions import resolve_distribution

    if args.seed is not None:
        config["seed"] = int(args.seed)

    if args.framework is not None:
        if args.framework not in FRAMEWORK_MAP:
            raise ValueError(
                f"Unknown framework: {args.framework!r}. "
                f"Available: {list(FRAMEWORK_MAP)}")
        fm = FRAMEWORK_MAP[args.framework]
        _set_nested(config, "training.drift_correction", fm["drift_correction"])
        _set_nested(config, "evaluation.final_finetune", fm["final_finetune"])

    if args.distribution_config is not None:
        dist = resolve_distribution(args.distribution_config)
        for k, v in dist.items():
            _set_nested(config, f"federation.{k}", v)

    if args.attack_method is not None:
        am = args.attack_method.lower()
        if am not in ATTACK_METHOD_MAP:
            raise ValueError(
                f"Unknown attack_method: {args.attack_method!r}. "
                f"Available: {list(ATTACK_METHOD_MAP)}")
        spec = ATTACK_METHOD_MAP[am]
        _set_nested(config, "backdoor.enabled", spec["enabled"])
        if spec["enabled"]:
            # 友好别名展开为两个正交轴：trigger × malicious_strategy
            _set_nested(config, "backdoor.trigger", spec["trigger"])
            _set_nested(config, "backdoor.malicious_strategy", spec["strategy"])

    if args.defense is not None:
        dfn = args.defense.lower()
        if dfn not in DEFENSE_CHOICES:
            raise ValueError(
                f"Unknown defense: {args.defense!r}. Available: {DEFENSE_CHOICES}")
        _set_nested(config, "defense.name", dfn)

    # run 命名规范（仅当提供了高层维度时覆盖）
    if any(v is not None for v in
           (args.framework, args.distribution_config, args.attack_method, args.defense)):
        fw = args.framework or config["training"].get("drift_correction", "fl")
        dist = args.distribution_config or config["federation"].get("partition", "dist")
        atk = args.attack_method or (
            config["backdoor"].get("trigger", "badnet")
            if config.get("backdoor", {}).get("enabled") else "none")
        seed = config.get("seed", 42)
        run_name = f"{fw}_{dist}_{atk}_seed{seed}"
        dfn = args.defense or config.get("defense", {}).get("name", "none")
        if str(dfn).lower() not in ("none", "", "off", "disabled"):
            run_name += f"_def-{dfn}"
        _set_nested(config, "wandb.run_name", run_name)
        print(f"[Config] run_name = {config['wandb']['run_name']}")

    return config


def load_config(path: str = "config/config.yaml") -> dict:
    """
    加载 config.yaml，支持：
      --config PATH                 用哪个配置文件（**必须在打开文件之前解析**，见下）
      --override key=value          覆盖任意字段（点号表示嵌套，如 federation.alpha=0.1）
      --framework / --distribution_config / --attack_method / --seed
                                    高层实验维度（展开为现有字段 + 生成 run_name）

    **曾经的 bug（静默跑错，已修）**：旧实现先 `open(path)` 再 parse_known_args()，
    解析出的 `args.config` 全仓库从未被使用 → `--config` 被**静默忽略**。
    后果：run_smoke.sh 传 `--config ../experiments/smoke-base.yaml` 完全无效，
    所谓的「10 client / 5 round / cifar10 的 3 分钟 smoke」实际每次都在跑
    config/config.yaml（cifar100 / 100 client / 40 round）。整个 L2 验收层失效，
    且日志里看不出任何异常。守卫：tests/test_config_cli.py
    """
    # 解析命令行参数（必须在读文件之前 —— --config 决定读哪个文件）
    parser = argparse.ArgumentParser()
    parser.add_argument("--config",   type=str, default=path)
    parser.add_argument("--override", type=str, action="append", default=[])
    parser.add_argument("--framework",           type=str, default=None)
    parser.add_argument("--distribution_config", type=str, default=None)
    parser.add_argument("--attack_method",       type=str, default=None)
    parser.add_argument("--defense",             type=str, default=None)
    parser.add_argument("--seed",                type=str, default=None)
    args, _ = parser.parse_known_args()

    cfg_path = args.config or path
    print(f"[Config] loading {cfg_path}")
    with open(cfg_path, "r") as f:
        config = yaml.safe_load(f)

    # 溯源：yaml 原文（声明）的 hash 在任何 CLI 改动之前算；改动本身另记成 cli_overrides。
    # 6 个 def_* 格子就是 CLI 的 --defense none 静默盖掉了 yaml 的 median（FINDINGS F-001）。
    declared_config = copy.deepcopy(config)
    declared_sha = config_sha(declared_config)

    # 先应用高层维度（可被后续显式 --override 进一步覆盖）
    config = apply_experiment_args(config, args)

    # 应用 --override
    for override in args.override:
        key_path, value = override.split("=", 1)
        keys = key_path.split(".")
        d = config
        for k in keys[:-1]:
            d = d[k]
        # 尝试转换类型
        try:
            value = yaml.safe_load(value)   # 自动识别 bool/int/float/string
        except Exception:
            pass
        d[keys[-1]] = value
        print(f"[Config] Override: {key_path} = {value}")

    # 只记录、不拦截：CLI 相对 yaml 改了哪些叶子值（wandb.* 是簿记字段，不算）。
    cli_overrides = [d for d in flat_diff(declared_config, config)
                     if not str(d[0]).startswith("wandb.")]

    # ── 兼容性校验：挡掉会「静默跑错」的跨轴组合（见 config_validate.py）──
    # 必须在构建任何模型/客户端之前，否则 24 小时后才发现那一格没有意义。
    # strict_orthogonality=true 时把「攻击 × 方法不正交」也升级为错误。
    validate_config(
        config,
        strict_orthogonality=bool(
            (config.get("experiment") or {}).get("strict_orthogonality", False)))

    # [Provenance] 一行：git / 口径版本 / config_sha / run_id / cli_overrides → metrics.json 的 run.provenance
    print_provenance(config, declared_sha=declared_sha, cli_overrides=cli_overrides)

    return config


def set_seed(seed: int):
    """
    固定随机种子，保证实验可复现。
    FL 的随机性来自三处：numpy（分区/采样）、tensorflow（初始化）、
    **Python random（各方法客户端每个 epoch 的 batch 洗牌）**。

    第三处曾被漏掉：`hier_fedrep.py` / `client_pfedme.py` / `hier_ditto.py` /
    `hier_ditto_rep.py` / `hier_pfedme_rep.py` 的本地训练循环都用
    `random.shuffle(eb)` 打乱 batch 顺序。不播它 → **同一个 seed 重跑对不上**，
    Rep/Ditto/pFedMe 全家（即 Experiment 3 的全部格子）都受影响。
    """
    random.seed(seed)
    np.random.seed(seed)
    tf.random.set_seed(seed)
    print(f"[Setup] Random seed: {seed}")


def build_clients(images_np, labels_np, global_model, config, s3_out=None):
    """
    数据分区 + 批量实例化所有客户端。

    S3 划分（`federation.partition ∈ S3_PARTITIONS`，data/designed_partition.py）时，
    每个 edge 的干净集索引写进可选出参 `s3_out["clean_indices"]`（S3 本身不使用，S6 / 阶段三用）。

    每个客户端拿到：
      - 自己的 dataset partition
      - 全局模型的独立副本（clone_model，不共享权重对象）
      - per-client 同分布测试集：从该 client **自己的分片内部**按
        `data.per_client_test_ratio` 切出（`split_client_train_test`），
        与官方 test split 无关

    注：曾有 `x_test_np` / `y_test_np` 两个参数，docstring 声称「存在时注入」，
    但函数体里**从未引用过**——看起来像做了训练/评估隔离，实际没有。已删除，
    以免再次误导。真正的隔离在调用方：只传 x_train/y_train。

    Returns:
        clients     : List[FLClient]
        assignments : List[int] or None
                      仅 superclass_pathological 分区时非 None，
                      供 build_edge_servers 直接使用，跳过再分配步骤。
        edge_fine_classes : List[set] or None
                      仅 superclass_pathological 时非 None，供构建 per-edge 测试集。
    """
    n_clients = config["federation"]["n_clients"]
    partition = config["federation"]["partition"]
    alpha     = config["federation"].get("alpha", 0.5)

    assignments       = None
    edge_fine_classes = None
    s3                = None

    if partition == "iid":
        client_datasets, client_indices = iid_partition(images_np, labels_np, n_clients, config)

    elif partition == "noniid":
        client_datasets, client_indices = noniid_partition(
            images_np, labels_np, n_clients, config, alpha=alpha
        )

    elif partition == "pathological":
        client_datasets, client_indices = pathological_noniid_partition(
            images_np, labels_np, n_clients, config,
            classes_per_client=config["federation"].get("classes_per_client", 10)
        )

    elif partition == "hierarchical":
        # 层级两段式划分（任务1 核心）：先 inter_edge 分到 edge，再 intra_edge 分到 client。
        # 返回 assignments，走 baked 通道（与 superclass_pathological 同款）。
        from data.hierarchical_partition import hierarchical_partition
        n_edges   = config["federation"]["n_edges"]
        inter_cfg = config["federation"]["inter_edge"]
        intra_cfg = config["federation"]["intra_edge"]
        min_samp  = int(config["federation"].get("min_samples", 10))
        client_datasets, client_indices, assignments = hierarchical_partition(
            images_np, labels_np, n_clients, n_edges,
            inter_cfg, intra_cfg, config,
            min_samples=min_samp, seed=config.get("seed", 42),
        )

    elif partition == "superclass_pathological":
        # 导入聚类模块，构建每个 edge 的细粒度类别集合
        from data.clustering import (
            _CIFAR10_SEMANTIC_GROUPS,
            _CIFAR100_SEMANTIC_GROUPS,
            _build_cifar100_edge_groups,
            _superclass_groups_to_fineclasses,
        )
        n_edges  = config["federation"]["n_edges"]
        dataset  = config["data"]["dataset"].lower()

        if dataset == "cifar10" and n_edges in _CIFAR10_SEMANTIC_GROUPS:
            edge_fine_classes = _CIFAR10_SEMANTIC_GROUPS[n_edges]
        elif dataset == "cifar100":
            if n_edges in _CIFAR100_SEMANTIC_GROUPS:
                sc_groups = _CIFAR100_SEMANTIC_GROUPS[n_edges]
            else:
                sc_groups = _build_cifar100_edge_groups(n_edges)
            edge_fine_classes = _superclass_groups_to_fineclasses(sc_groups)
        else:
            # Tiny-ImageNet 等：按 ID 区间均匀划分
            num_classes = config["data"]["num_classes"]
            cpe = num_classes // n_edges
            edge_fine_classes = [
                set(range(e * cpe, (e + 1) * cpe if e < n_edges - 1 else num_classes))
                for e in range(n_edges)
            ]

        client_datasets, client_indices, assignments = superclass_edge_partition(
            images_np, labels_np, n_clients, config, edge_fine_classes
        )

    elif partition in S3_PARTITIONS:
        # S3（Exp3 改版 §2；D-062 … D-068）：等大小、无放回、先切 edge 干净集、自带 train/留出切分；
        # 随机性只来自 default_rng([seed, RNG_TAG])，不碰全局 np.random。纯 numpy：data/designed_partition.py
        s3 = designed_partition(labels_np, config)
        assignments = list(s3["assignments"])

    else:
        raise ValueError(f"Unknown partition type: {partition}")

    if s3 is None:
        # per-client 测试集：从每个 client 自身的训练数据中划出 test_ratio（PFLlib 做法）
        test_ratio = config.get("data", {}).get("per_client_test_ratio", 0.2)
        client_datasets, client_indices, client_test_datasets = split_client_train_test(
            images_np, labels_np, client_indices, config, test_ratio=test_ratio
        )
    else:
        client_indices = s3["train_indices"]
        client_datasets = [make_client_dataset(images_np, labels_np, idx, config, shuffle=True)
                           for idx in client_indices]
        client_test_datasets = [make_client_dataset(images_np, labels_np, idx, config, shuffle=False)
                                for idx in s3["test_indices"]]
        print(f"[Train/Test split] {len(client_indices)} clients | S3 {partition} | "
              f"train={len(client_indices[0])}, test={len(s3['test_indices'][0])} samples each")

    # ── 后门攻击：恶意客户端用投毒数据集替换原本地数据集 ───────────────────
    bd_cfg        = config.get("backdoor", {})
    bd_enabled    = bool(bd_cfg.get("enabled", False))
    # by_edge 布点（Experiment 3）需要在解析恶意端**之前**就有确定的 client→edge 归属。
    # 非 baked 分区（如 noniid）此处 assignments 仍是 None，而 edge_assignment=block 是确定性的
    # → 提前算出来，同一份既喂给恶意端解析、又作为 baked 传给 build_edge_servers，保证
    # 「布点依据的 edge 归属」与「实际建 edge 的归属」完全一致（否则 by_edge 会拿到 None 报错，
    # 或与真实 edge 归属不符）。
    if assignments is None and \
            str(config["federation"].get("edge_assignment", "random")).lower() == "block":
        n_edges = int(config["federation"]["n_edges"])
        assignments = block_assignment(list(range(int(n_clients))), n_edges)
    # 解析恶意客户端（默认跨 edge 分散，需要 assignments；非 baked 分区退化为等距）。
    # 解析结果写回 bd_cfg["malicious_ids"]，保证 run_experiment 后续调用一致。
    malicious_ids = resolve_malicious_ids(
        bd_cfg, n_clients, assignments=assignments, seed=config.get("seed", 42))
    if config["federation"].get("virtual_groups") is not None:
        # D-153 虚拟组（配对拓扑实验的平坦臂）：上面按 G 个虚拟组的块归属解析了攻击者（与 n_edges = G 时
        # 逐个相同）；真实边缘只有 n_edges 个（= 1）→ 建边缘用的归属全部归 0。
        print(f"[VirtualGroups] G={int(config['federation']['virtual_groups'])} | "
              f"group_of_client=block | real_edges={int(config['federation']['n_edges'])}")
        assignments = [0] * int(n_clients)
    if bd_enabled:
        bd_cfg["malicious_ids"] = sorted(int(i) for i in malicious_ids)
        print(f"[Backdoor] resolved malicious clients "
              f"(placement={bd_cfg.get('malicious_placement', 'spread')}): "
              f"{bd_cfg['malicious_ids']}")
        # 恶意端训练数据占比（只打印）：旧 noniid 划分客户端不等大 → 不再恰为名义的 10%（D-098；CCSF 要报告）
        _n_all = sum(len(ix) for ix in client_indices)
        _n_mal = sum(len(client_indices[i]) for i in bd_cfg["malicious_ids"] if i < len(client_indices))
        print(f"[MalShare] n_mal={_n_mal} | n_all={_n_all} | share={(_n_mal / _n_all if _n_all else 0.0):.4f}")
    if s3 is not None:
        # 自描述（S3）：[Partition] + 每 edge 一条 [PartitionEdge] → metrics.json 的 run.data（collect_metrics schema 6）
        for ln in data_lines(s3, malicious_ids=sorted(malicious_ids) if bd_enabled else None):
            print(ln)
        if s3_out is not None:
            s3_out["clean_indices"] = s3["clean_indices"]
    bd_trigger    = (build_trigger(bd_cfg, img_size=config["data"]["img_size"], config=config)
                     if bd_enabled else None)
    bd_target     = int(bd_cfg.get("target_label", 9))
    bd_poison     = float(bd_cfg.get("poison_ratio", 0.5))
    strategy      = str(bd_cfg.get("malicious_strategy", "vanilla")).lower()
    trigger_kind  = bd_cfg.get("trigger", "badnet")

    # DBA：每个恶意客户端分到一个**局部**触发器用于投毒（评估侧用全局触发器）
    dba_triggers  = (make_dba_local_triggers(bd_cfg, malicious_ids, config=config)
                     if (bd_enabled and trigger_kind == "dba") else {})
    # 动态投毒策略（Phase 2 CerP/Bad-PFL）：恶意客户端保留 clean 数据，训练时动态投毒。
    # static（D-141）也在这一组：它保留干净数据、在 on_batch 里逐批加静态触发器（不调 build_poisoned_dataset），
    # 并且与 Bad-PFL 一样强制串行收集（用户 11-24 拍板：此前所有 P2 run 都是串行，执行路径与 Bad-PFL 对照相同）。
    dynamic_poison = strategy in ("cerp", "badpfl", "static")

    # 安全防护：CerP/Bad-PFL 的恶意客户端用自定义 eager 训练（可训练触发器 / generator），
    # 与良性客户端的 @tf.function 路径在线程池里并发**可能**互相污染 TF 图（reshape/形状错乱）。
    # 默认对动态策略强制串行收集（n_workers=1）保安全；但串行在大模型（ResNet）+ 多客户端下
    # 太慢，故提供 opt-in：federation.badpfl_allow_parallel=true 时改走并行（用 config 的 n_workers）。
    # Neurotoxin 已复用 @tf.function 路径，无需串行。
    if bd_enabled and dynamic_poison:
        if bool(config["federation"].get("badpfl_allow_parallel", False)):
            nw = int(config["federation"].get("n_workers", 4))
            print(f"[Backdoor] strategy={strategy}: badpfl_allow_parallel=true → 并行收集 "
                  f"(federation.n_workers={nw})。⚠️ eager FGSM/生成器 与良性 @tf.function 并发有"
                  f"已知污染风险；若 ASR/acc 与串行对不上，去掉该开关回退串行核对。")
        else:
            config["federation"]["n_workers"] = 1
            print(f"[Backdoor] strategy={strategy}: forcing serial client collection "
                  f"(federation.n_workers=1) to avoid eager/@tf.function 线程冲突。"
                  f"（设 federation.badpfl_allow_parallel=true 可并行提速，注意上述风险）")

    # P4（对齐官方 fba.py:27）：adversary 持有**单一共享** generator+optimizer，所有恶意端
    # download-optimize-return 累积到同一对象。默认关（每端独立），
    # config.backdoor.badpfl_shared_generator=true 时启用。n_workers=1 串行故无线程安全问题。
    shared_gen = shared_opt = None
    if bd_enabled and strategy == "badpfl" and bd_cfg.get("badpfl_shared_generator", False):
        _img = int(config["data"]["img_size"])
        shared_gen = build_generator(config, img_size=_img, channels=3)
        shared_opt = tf.keras.optimizers.Adam(
            learning_rate=float(bd_cfg.get("badpfl_gen_lr", 0.01)))
        print("[Backdoor] P4: single SHARED generator across all malicious clients "
              "(adversary-held; download-optimize-return).")

    # 类解析走单一入口：攻击/防御都是 mixin，与 PFL 方法类**组合**而非替换。
    BenignCls, MaliciousCls = resolve_client_classes(config)
    print(f"[Setup] client classes | benign={BenignCls.__name__} | "
          f"malicious={MaliciousCls.__name__}")

    clients = []
    for i, (ds, indices) in enumerate(zip(client_datasets, client_indices)):
        clean_ds = ds  # 未投毒本地训练集（Neurotoxin 算 benign 梯度 mask 用）
        is_mal  = bd_enabled and (i in malicious_ids)
        use_cls = MaliciousCls if is_mal else BenignCls
        if is_mal:
            if not dynamic_poison:
                # 静态投毒：构造 client 前替换数据集（DBA 用局部触发器，否则用统一触发器）
                poison_trig = dba_triggers.get(i, bd_trigger)
                # 每个恶意客户端一条独立、可复现的 RNG 流（seed, client_id）
                ds = build_poisoned_dataset(
                    images_np, labels_np, indices, config,
                    poison_trig, bd_target, bd_poison,
                    rng=np.random.default_rng([int(config.get("seed", 42)), i]))
            print(f"[Backdoor] Client {i} MALICIOUS | strategy={strategy} | "
                  f"trigger={trigger_kind} | target={bd_target} | poison={bd_poison}"
                  f"{' | dynamic-poison (clean kept)' if dynamic_poison else ''}")
        client_model = clone_model(global_model)
        client = use_cls(client_id=i, dataset=ds, model=client_model,
                         config=config, n_samples=len(indices))
        client.is_malicious = is_mal
        # static（D-141）：投毒侧触发器 —— DBA = 本端局部触发器，其余 = 统一触发器（与旧路径同一个表达式）
        if is_mal and hasattr(client, "set_static_trigger"):
            client.set_static_trigger(dba_triggers.get(i, bd_trigger))
        # P4：把同一个共享 generator+optimizer 注入每个恶意端（未启用时 shared_gen=None）
        if is_mal and shared_gen is not None and hasattr(client, "set_shared_generator"):
            client.set_shared_generator(shared_gen, shared_opt)
        # Neurotoxin：注入干净数据集（仅用于算 benign 梯度 mask，不参与投毒训练）
        if is_mal and hasattr(client, "set_clean_dataset"):
            client.set_clean_dataset(clean_ds)
        # A25 per_epoch 管线的数据源（只存全局数组的引用 + 本端训练索引，不复制）。
        # legacy 管线下不会被读到。静态投毒（vanilla/neurotoxin）与 per_epoch 不兼容，
        # config_validate 已拒绝 —— 否则恶意端会绕过投毒数据集、静默变成良性端。
        # 同样的三种静态触发器在 per_epoch 下请用 static（on_batch 逐批投毒，D-141）。
        client.set_train_source(images_np, labels_np, indices)
        if client_test_datasets is not None:
            client.set_test_dataset(client_test_datasets[i])
        # Store training class set for per-edge test dataset construction later.
        client.held_classes = set(np.unique(labels_np[indices]).tolist())
        clients.append(client)

    print(f"[Setup] {len(clients)} clients built "
          f"({partition}"
          f"{f', α={alpha}' if partition == 'noniid' else ''})"
          f"{' | per-client test sets injected' if client_test_datasets else ''}")
    return clients, assignments, edge_fine_classes


def build_edge_servers(clients, global_model, config,
                        precomputed_assignments=None):
    """
    根据 config 选择分配策略，把客户端分配给 Edge Server。

    两个分配策略：
        random:   随机均匀分配（baseline）
        gradient: warm-up 后基于梯度相似度聚类分配

    分配完成后，EdgeServer 内部用 client_fraction 控制每轮参与比例。

    Args:
        precomputed_assignments: 若非 None，直接使用该分配（跳过策略选择）。
                                 由 superclass_pathological 分区预先计算。
    """
    n_edges  = config["federation"]["n_edges"]
    strategy = config["federation"].get("edge_assignment", "random")

    # ── Step 1：决定分配方案 ──────────────────────────────
    if precomputed_assignments is not None:
        assignments = precomputed_assignments
        print(f"[Assignment] Using pre-baked superclass assignments | {n_edges} edges")

    elif strategy == "random":
        assignments = random_assignment(clients, n_edges)

    elif strategy == "block":
        # 确定性连续分块，供 Experiment 3 精确布点（by_edge）用
        assignments = block_assignment(clients, n_edges)

    elif strategy == "gradient":
        assignments = warmup_gradient_assignment(
            clients, global_model, n_edges, config
        )

    elif strategy == "histogram":
        assignments = histogram_assignment(
            clients, n_edges, config
        )

    elif strategy == "semantic":
        # 语义分配：基于客户端数据的标签分布与 Edge 服务器的类别分布的匹配度来分配。
        # 需要先统计每个客户端的数据标签分布，再根据预设的 Edge 服务器类别分布进行匹配分配。
        assignments = semantic_assignment(clients, n_edges, config)

    else:
        raise ValueError(f"Unknown edge_assignment: {strategy}")

    # ── Step 2a：（可选）划分 train / test client ─────────────────
    # test-client 评估设定：把一定比例的 client 整体留出，不参与任何 FL 训练，
    # 其数据（含 per-client test 部分）在训练中从不泄露；训练结束后这些 test
    # client 接收其分配 edge 的模型、做一组微调，再在留出的 test 数据上评估，
    # 衡量模型对「新客户端」的泛化能力。train client 行为不变。
    eval_cfg   = config.get("evaluation", {})
    tc_enabled = bool(eval_cfg.get("test_client_eval", False))
    tc_ratio   = float(eval_cfg.get("test_client_ratio", 0.2))
    n_clients  = len(clients)
    is_test    = np.zeros(n_clients, dtype=bool)
    if tc_enabled and tc_ratio > 0:
        n_test = max(1, int(n_clients * tc_ratio))
        test_idx = np.random.choice(n_clients, n_test, replace=False)
        is_test[test_idx] = True
        print(f"[Test-client holdout] {n_test}/{n_clients} clients held out "
              f"(ratio={tc_ratio}); excluded from FL training.")

    # ── Step 2b：按分配方案构建 EdgeServer（仅 train client 入 edge） ──────
    test_clients  = []
    client_groups = [[] for _ in range(n_edges)]
    for client_idx, edge_idx in enumerate(assignments):
        c = clients[client_idx]
        if is_test[client_idx]:
            c.is_test_client = True
            c.assigned_edge  = int(edge_idx)
            test_clients.append(c)
        else:
            c.is_test_client = False
            c.assigned_edge  = int(edge_idx)
            client_groups[edge_idx].append(c)

    edge_servers = []
    for i, group in enumerate(client_groups):
        if len(group) == 0:
            # 分配不均时的保护
            print(f"  Warning: Edge {i} has 0 clients, "
                  f"check n_edges vs n_clients")
            continue
        edge_model = clone_model(global_model)
        _, EdgeCls = _select_method_classes(config)
        edge       = EdgeCls(
            edge_id=i,
            clients=group,
            model=edge_model,
            config=config
        )
        edge_servers.append(edge)

    effective_strategy = "superclass_baked" if precomputed_assignments is not None else strategy
    print(f"\n[Setup] Built {len(edge_servers)} edge servers "
          f"(strategy={effective_strategy})")
    for e in edge_servers:
        print(f"  Edge {e.edge_id}: "
              f"{len(e.clients)} clients | "
              f"{e.n_samples} samples")
    if test_clients:
        print(f"  [Held-out] {len(test_clients)} test clients "
              f"(not in any edge training set)")

    return edge_servers, test_clients

def run_experiment(config_path="config/config.yaml"):
    config       = load_config(config_path)
    set_seed(config.get("seed", 42))
    # A15 / D-028：GPU 算子确定性（为内部效度，比官方更严）。必须在建任何模型之前。
    # 若容器 TF 有算子不支持（UnimplementedError）或慢得不可接受 → 回审计重议。
    # 验收：[Checksum] 行在同 seed 两次 run 的前 5 轮逐轮相同。
    if get_switch(config, "training.deterministic_ops"):
        tf.config.experimental.enable_op_determinism()
        print("[Setup] tf.config.experimental.enable_op_determinism() 已开启（A15）")

    print("[Setup] Loading dataset...")
    dataset_name = config["data"].get("dataset", "cifar10").lower()
    if dataset_name == "cifar10":
        train_ds, test_ds, x_train, y_train, x_test, y_test = load_cifar10(config)
    elif dataset_name == "cifar100":
        train_ds, test_ds, x_train, y_train, x_test, y_test = load_cifar100(config)
    elif dataset_name in ("imagenet", "imagenet1k"):
        train_ds, test_ds, x_train, y_train, x_test, y_test = load_imagenet(config)
    else:
        raise ValueError(f"Unknown dataset: '{dataset_name}'. "
                         "Supported: cifar10, cifar100, imagenet")

    print("[Setup] Building global model...")
    global_model = build_model(
        input_shape=(config["data"]["img_size"],
                     config["data"]["img_size"], 3),
        num_classes=config["data"]["num_classes"],
        arch=config["model"]["arch"],
        rep_dim=int(config["model"].get("rep_dim", 64))
    )
    global_model.summary()

    print("[Setup] Building clients...")
    # ImageNet 不返回 x_train numpy 数组（内存不够），只用 y_train 做分区索引
    # partition 函数只需要 labels_np 来统计类别分布，images 用 train_ds 代替
    baked_assignments = None
    edge_fine_classes = None

    # 合并全量数据后分区（PFLlib 标准做法）：确保 per-client train/test 同分布。
    #
    # **合并本身不造成泄漏**，这一点曾经被我们自己误判过一次。关键性质是：
    # `noniid_partition` 是一个**划分**，x_all 的每个 index 只归属一个客户端；
    # `split_client_train_test` 再在**每个客户端分片内部**切 train/test。
    # 于是「所有客户端留出分片的并集」与「所有训练数据的并集」**全局不相交** ——
    # 这才是真正的留出集，而且它保住了全部 60k 数据和 PFLlib 口径。
    #
    # 真正错过的地方不在这里，而在评估侧：曾经把**原始 x_test 数组**又当成一份
    # 独立探针拿去算六个 ASR（main.py:706 → backdoor_server.py:121-155）。
    # 一旦合并，官方 test split 里的图已经分给客户端了，再拿它当探针就等于在
    # 训练过的图上测攻击成功率。现在 ASR 一律测在留出分片上（见下方 cloud 构造）。
    x_all = np.concatenate([x_train, x_test], axis=0)
    y_all = np.concatenate([y_train, y_test], axis=0)
    s3_out = {}
    clients, baked_assignments, edge_fine_classes = build_clients(
        x_all, y_all, global_model, config, s3_out=s3_out
    )
    print(f"[Setup] client pool = train+test merged ({len(y_all)} samples), "
          f"每客户端分片内部再按 data.per_client_test_ratio 切 train/test；"
          f"三层 ASR 与 pm_acc 都测在这些留出分片上")

    # 把 clients 分组给 Edge Server
    print("[Setup] Building edge servers...")
    edge_servers, test_clients = build_edge_servers(
        clients, global_model, config,
        precomputed_assignments=baked_assignments)
    # S3：每个 edge 的干净集（D-064；与全部客户端分片不相交）。S3 只挂上、不使用 —— S6 / 阶段三用。
    for edge in edge_servers:
        edge.clean_indices = (s3_out["clean_indices"][edge.edge_id]
                              if "clean_indices" in s3_out else None)
    # S6b（D-087）：在线 c_k 要在 edge 干净集上跑 NCM + PGD → 开关开时把干净集图像 / 标签挂到 edge 上
    # （x_all 已是模型输入空间；顺序 = clean_indices 的顺序，取前 n 张是确定性的）。
    # 阶段三 SA1（D-108）：上传前加固同样要 edge 干净集。
    # 方向 2（defense.name = edge_ref，D-131）：边缘干净集是参照打分的信任锚。
    # D-152：边缘层 FLTrust 的根数据集同样是边缘干净集。
    _clean_anchor = str((config.get("defense") or {}).get("name", "none")).lower() in ("edge_ref", "fltrust")
    if get_switch(config, "evaluation.update_ck") or get_switch(config, "defense.edge_harden") or _clean_anchor:
        for edge in edge_servers:
            if edge.clean_indices is None or len(edge.clean_indices) == 0:
                raise ValueError(f"evaluation.update_ck / defense.edge_harden / edge_ref / fltrust：edge {edge.edge_id} 没有干净集"
                                 f"（federation.partition 须是 S3 划分且 clean_per_edge ≥ 1）")
            _ci = np.asarray(edge.clean_indices)
            edge.clean_x = np.asarray(x_all[_ci], dtype=np.float32)
            edge.clean_y = np.asarray(y_all[_ci]).reshape(-1).astype(np.int64)

    # 为每个 edge 注入与其训练分布匹配的测试集（EM 评估用）。
    # superclass_pathological：使用预定义的超类细粒度类集合。
    # 其他分区（pathological/noniid/iid）：从 client.held_classes 推断每个 edge 实际训练的类别。
    # 不注入时，edge 退化为在全体测试集上评估，会导致 loss 和 acc 正相关的假象
    # （模型对训练类自信，对未训练类高度错误 → 全集 loss 远高于随机，全集 acc 虚低）。
    print("[Setup] Building per-edge test datasets (superclass-aware)...")

    for edge in edge_servers:
        e_test_ds = merge_test_datasets(edge.clients, config["data"]["batch_size"])
        edge.set_test_dataset(e_test_ds)

    g_test_ds = merge_test_datasets(edge_servers, config["data"]["batch_size"])

    # ── 后门攻击：用 BackdoorCloudServer + fix-frequency 强制参与 ───────────
    bd_cfg     = config.get("backdoor", {})
    bd_enabled = bool(bd_cfg.get("enabled", False))
    if bd_enabled:
        malicious_ids = get_malicious_ids(bd_cfg)
        # 投毒侧静态触发器（badnet/blended，或 DBA 全局触发器）
        bd_trigger    = build_trigger(bd_cfg, img_size=config["data"]["img_size"],
                                      config=config)
        # 评估侧 trigger 统一为 (model, x, y)：静态触发器忽略 model/y。
        # CerP/Bad-PFL 动态触发器在此处替换为真正依赖 model/y 的评估触发器。
        eval_trigger  = build_eval_trigger(bd_cfg, bd_trigger, clients, config)
        # A02：固定的评估攻击者（开关 backdoor.eval_xi_model=fixed_attacker 时才用到，
        # 但一律选出来并自描述 —— 哪一格用了谁，事后能从 metrics.json 核对）
        eval_attacker = select_eval_attacker(clients, malicious_ids, config.get("seed", 42))
        print(format_kv("[设定5]", {
            "eval_attacker": None if eval_attacker is None else int(eval_attacker.client_id),
            "eval_attacker_edge": (None if eval_attacker is None
                                   else int(getattr(eval_attacker, "assigned_edge", -1))),
            "eval_xi_model": get_switch(config, "backdoor.eval_xi_model"),
        }))
        cloud = BackdoorCloudServer(
            global_model=global_model,
            edge_servers=edge_servers,
            test_dataset=g_test_ds,
            config=config,
            bd_cfg=bd_cfg,
            x_test=x_test, y_test=y_test,
            trigger_fn=eval_trigger,
            malicious_ids=malicious_ids,
            eval_attacker=eval_attacker,
        )
        # fix-frequency 强制参与（**默认关闭**）：把恶意客户端每 Q 轮强制选进它所在 edge。
        # ⚠️ 这是「投毒时间模式」实验用的接口，**不是默认行为**。开着它会破坏「所有客户端
        #    同概率被抽取」的前提，并在恶意端密集的 edge 上**饿死良性端**：
        #    install_forced_participation 的补位循环只砍良性、绝不砍恶意，所以当某 edge 的
        #    恶意端数 ≥ 该 edge 的抽样名额 int(frac·n_edge) 时，该 edge **一个良性端都进不来**
        #    → FedRep 下这些良性端的私有 head 永不训练 → pm_acc 崩（exp006 即栽于此）。
        # 需要连续/累积型攻击每轮在场做投毒时间实验时，显式置 backdoor.forced_participation=true
        # （strategy∈{neurotoxin,badpfl,cerp} 时用 Q=1，其余用 attack_freq_Q）。
        strategy = str(bd_cfg.get("malicious_strategy", "vanilla")).lower()
        if bool(bd_cfg.get("forced_participation", False)):
            CONTINUOUS = ("neurotoxin", "badpfl", "cerp")
            Q = 1 if strategy in CONTINUOUS else int(bd_cfg.get("attack_freq_Q", 10))
            print(f"[Backdoor] forced_participation=true | strategy={strategy} | Q={Q} "
                  f"—— 恶意端被强制选入（⚠️ 非同概率抽样；投毒时间模式实验专用）。")
            for mc in clients:
                if int(mc.client_id) in malicious_ids:
                    install_forced_participation(edge_servers, mc, Q)
        else:
            print("[Backdoor] forced_participation=false | 恶意端与良性端**同概率**被抽取"
                  "（无强制参与）。")
    else:
        cloud = CloudServer(
            global_model=global_model,
            edge_servers=edge_servers,
            test_dataset=g_test_ds,
            config=config
        )

    logger = None
    if config.get("wandb", {}).get("enabled", False):
        logger = FLLogger(config)

    print("\n" + "=" * 52)
    print(" HierFAVG Training Start")
    print("=" * 52)
    history = cloud.run(logger=logger)

    if logger is not None:
        logger.finish()

    _print_summary(history)

    method   = config["training"].get("drift_correction", "fedavg")
    run_name = config.get("wandb", {}).get("run_name", method)
    eval_cfg = config.get("evaluation", {})
    pm_steps = int(eval_cfg.get("pm_steps", 1))

    # 最后微调选项：PM 评估前对下发的 edge 模型做少步本地微调
    # （主要用于 Hier-FedAvg 等无个性化模型的方法，得到「FedAvg + 微调」baseline）。
    do_final_ft = bool(eval_cfg.get("final_finetune", False))
    ft_steps    = int(eval_cfg.get("final_finetune_steps", pm_steps))
    ft_lr       = float(eval_cfg.get("final_finetune_lr",
                                     config["training"]["learning_rate"]))

    # GM
    print("\n[Final Report] GM")
    generate_report(
        model        = cloud.global_model,
        test_dataset = test_ds,
        save_path    = f"report_GM_{run_name}.txt"
    )

    # EM（每个 edge 单独报告）
    for edge in edge_servers:
        print(f"\n[Final Report] EM — Edge {edge.edge_id}")
        generate_report(
            model        = edge.model,
            test_dataset = edge.get_test_dataset(),
            save_path    = f"report_EM_edge{edge.edge_id}_{run_name}.txt"
        )

    # PM（所有客户端汇总）
    print("\n[Final Report] PM — collecting predictions from all clients...")
    if do_final_ft:
        print(f"  [Final fine-tuning] enabled | steps={ft_steps}, lr={ft_lr}")
    all_labels, all_preds, all_probs = [], [], []
    pm_accs, pm_ns = [], []

    for edge in edge_servers:
        for client in edge.clients:
            if do_final_ft:
                # 下发 edge 模型 + 少步本地微调，微调后的模型留在 client.model
                _finetune_client_model(client, edge.model.get_weights(),
                                       ft_steps, ft_lr)
            ds = client.test_dataset if client.test_dataset is not None \
                else edge.get_test_dataset()
            c_correct = c_total = 0
            for x, y in ds:
                probs = client.model(x, training=False).numpy()
                preds = np.argmax(probs, axis=1)
                yn    = y.numpy()
                all_probs.append(probs)
                all_preds.append(preds)
                all_labels.append(yn)
                c_correct += int(np.sum(preds == yn))
                c_total   += int(len(yn))
            c_acc = c_correct / c_total if c_total else 0.0
            pm_accs.append(c_acc)
            pm_ns.append(c_total)
            tag = "finetuned " if do_final_ft else ""
            print(f"  [Client {client.client_id:>2}] {tag}C-Acc={c_acc:.4f} (n={c_total})")

    all_labels = np.concatenate(all_labels)
    all_preds  = np.concatenate(all_preds)
    all_probs  = np.concatenate(all_probs)

    _tot  = sum(pm_ns)
    _wacc = sum(a * n / _tot for a, n in zip(pm_accs, pm_ns)) if _tot else 0.0
    _ftlabel = " (after final fine-tuning)" if do_final_ft else ""
    print(f"\n[Final PM]{_ftlabel} weighted C-Acc = {_wacc:.4f} "
          f"over {len(pm_ns)} clients / {_tot} samples")

    generate_report(
        model        = None,           # PM 直接传预计算结果
        test_dataset = None,
        all_labels   = all_labels,
        all_preds    = all_preds,
        all_probs    = all_probs,
        save_path    = f"report_PM_{run_name}.txt"
    )

    # Held-out test-client 评估（仅当启用了 test-client 留出设定时）
    if test_clients:
        _evaluate_test_clients(test_clients, edge_servers, global_model,
                               config, test_ds)

    return history

def _finetune_client_model(client, src_weights, steps, lr):
    """
    把下发模型 src_weights 载入 client.model，在 client 自身训练数据上微调
    steps 个 epoch（每次用全新 SGD，避免跨 client 状态与优化器变量集冲突）。
    微调后的模型留在 client.model 供后续评估。
    """
    client.model.set_weights(src_weights)
    opt = tf.keras.optimizers.SGD(learning_rate=lr)
    for _ in range(int(steps)):
        for x, y in client.dataset:
            with tf.GradientTape() as tape:
                loss = client.loss_fn(y, client.model(x, training=True))
            grads = tape.gradient(loss, client.model.trainable_variables)
            opt.apply_gradients(zip(grads, client.model.trainable_variables))


def _evaluate_test_clients(test_clients, edge_servers, global_model, config,
                           fallback_test_ds):
    """
    Held-out test-client 评估（衡量对新客户端的泛化）：

      每个 test client 接收其分配 edge 的模型（下发模型），在自身 train 数据上
      微调 test_finetune_steps 个 epoch，再在训练中从未泄露的 per-client test
      数据上评估。结果按样本数加权汇总后直接打印到日志（不生成报告文件）。

    train client 不受影响；test client 全程未参与任何 FL 训练。
    """
    eval_cfg = config.get("evaluation", {})
    steps    = int(eval_cfg.get("test_finetune_steps",
                                eval_cfg.get("pm_steps", 1)))
    lr       = float(eval_cfg.get("test_finetune_lr",
                                  config["training"]["learning_rate"]))
    loss_fn  = tf.keras.losses.SparseCategoricalCrossentropy()
    edge_by_id = {e.edge_id: e for e in edge_servers}

    print("\n" + "=" * 52)
    print(f" Held-out Test-Client Evaluation "
          f"(finetune {steps} epoch(s), lr={lr})")
    print("=" * 52)

    accs, losses, ns = [], [], []
    ft_model = clone_model(global_model)

    for tc in test_clients:
        edge  = edge_by_id.get(getattr(tc, "assigned_edge", None))
        src_w = edge.model.get_weights() if edge is not None \
            else global_model.get_weights()
        ft_model.set_weights(src_w)

        # 微调：在 test client 自身 train 数据上（每个 client 用全新 SGD）
        opt = tf.keras.optimizers.SGD(learning_rate=lr)
        for _ in range(steps):
            for x, y in tc.dataset:
                with tf.GradientTape() as tape:
                    loss = loss_fn(y, ft_model(x, training=True))
                grads = tape.gradient(loss, ft_model.trainable_variables)
                opt.apply_gradients(zip(grads, ft_model.trainable_variables))

        # 评估：在留出的 per-client test 数据上（从未参与训练）
        ds = tc.test_dataset if tc.test_dataset is not None else fallback_test_ds
        tl = tcorr = tn = 0
        for x, y in ds:
            p = ft_model(x, training=False).numpy()
            tl    += loss_fn(y, p).numpy() * x.shape[0]
            tcorr += np.sum(np.argmax(p, 1) == y.numpy())
            tn    += x.shape[0]
        if tn == 0:
            continue
        accs.append(tcorr / tn)
        losses.append(tl / tn)
        ns.append(tn)
        print(f"  [TestClient {tc.client_id:>2}] edge={getattr(tc,'assigned_edge','-')} "
              f"| n={tn} | acc={tcorr/tn:.4f} loss={tl/tn:.4f}")

    if not ns:
        print("  [Held-out] no test client produced predictions.")
        return

    total = sum(ns)
    wacc  = sum(a * n / total for a, n in zip(accs, ns))
    wloss = sum(l * n / total for l, n in zip(losses, ns))
    print(f"\n  Held-out test-client: weighted acc={wacc:.4f} | loss={wloss:.4f} "
          f"over {len(ns)} clients / {total} samples")


def _print_summary(history: dict):
    # S5：开了评估网格时，非全量轮的 global_acc 是 None（GM 只在全量点算）→ 只看评过的轮
    pts = [(r, a) for r, a in zip(history["round"], history["global_acc"]) if a is not None]
    if not pts:
        print("\n  （没有评估过全局模型，跳过总结）")
        return
    best_idx  = int(np.argmax([a for _, a in pts]))
    best_acc  = pts[best_idx][1]
    best_round = pts[best_idx][0]
    final_acc = pts[-1][1]

    print("\n" + "=" * 52)
    print(" Experiment Summary")
    print("=" * 52)
    print(f"  Best  global_acc : {best_acc:.4f}  (round {best_round})")
    print(f"  Final global_acc : {final_acc:.4f}")
    print(f"  Total rounds     : {len(history['round'])}")
    print("=" * 52)


if __name__ == "__main__":
    run_experiment()