# DIOL 0.1 · 1,016 项候选规则审计

[中文首页](../README.zh-CN.md) · [English results](guide.md) · [递归路径与证明](paths.md) · [兼容规则](compatibility.md)

## 基线与范围

本页记录 draft-0.1-r4 的兼容性计算结果，仅供复核。规则以同一快照的[英文规范](spec.md)和[英文治理条款](lifecycle.md)为准。

6 种 DATA × 13 种 M × 13 种 O，加两个端点，共 1,016 项。M 非零段使用 BY、BY-OW、BY-SOW。O 使用 BY、BY-TR、BY-STR。两者后缀均为空、NC、RC 或 RC-NC。零段不接受后缀。无后缀时商业政策自主，单独的 RC 递归保障获准用途的商业使用，RC-NC 则递归保留 NC。

每个场景检查 1,016 × 1,017 ÷ 2 = 516,636 对（含自身配对），共 1,549,908 次判定。

| 场景 | direct | upgrade | 通过本项检查 | 受阻 |
| --- | ---: | ---: | ---: | ---: |
| `training` 共同训练及交付 | 218,836 | 101,088 | 319,924 | 196,712 |
| `fusion` 实质融合后统一发布供训练 | 73,453 | 33,696 | 107,149 | 409,487 |
| `distribution` 原样并列销售的 DATA-NC 检查 | 129,795 | 0 | 129,795 | 386,841 |

- `training` 判断共同训练后能否对外提供满足 M/O 的模型。仅内部实验先查训练授权，交付冲突不直接禁止内部训练。模型能否商用另查 M 和实际条款。
- `fusion` 判断能否为不可分割的成果给出统一声明。`upgrade` 表示统一承诺使 W 或 T 的递归下限增强，仍属兼容。两份数据的 BY-SA 与 BY-NC 可能阻止融合发布，却允许共同训练。
- `distribution` 只检查收费交付的原样材料是否含 DATA-NC，分别保留原声明，不合并 M/O。`NC blocked` 表示禁售，免费分享另查分发权。`direct keep-originals` 仅表示没有发现 DATA-NC。0 与 NoAI 都不授予一般分发权。只卖 Bob 的独立贡献时，输入应只含实际交付物。

| 首个阻止原因 | training | fusion | distribution |
| --- | ---: | ---: | ---: |
| NoAI | 1,016 | 1,016 | 0 |
| NC | 0 | 0 | 386,841 |
| ND | 0 | 286,117 | 0 |
| data-conflict | 0 | 57,122 | 0 |
| M | 86,184 | 28,728 | 0 |
| O | 86,184 | 28,728 | 0 |
| M+O | 23,328 | 7,776 | 0 |

共 3 × 13 × 13 = 507 项带 DATA-NC。其余 509 项有 509 × 510 ÷ 2 = 129,795 对不触发禁售，含两个独立端点。ND 只阻止演绎发布，NoAI 只针对训练。

M 和 O 两个模块按等级对应的 169 个有序配对逐项一致。

## 合成批次与生成来源

对 13 种生成模型 O 承诺和 1,016 种候选批次声明做 13,208 次检查，6,046 次满足声明层面的要求。NoAI 不能用作训练批次。O-0 不添加条件。其余检查 DATA-BY、NC 和递归 O，不给 M 增加条件。

`--next-data` 给出一个最低示例。`--check-batch` 检查整理者的实际选择。涉及合成样本时，另对每个生成来源和它覆盖的材料核对实际 O。仅凭融合候选无法推断上游生成政策。详见[案例 18](examples.md)。

## 融合等价

逐一重新解析 107,149 对可融合输入的统一声明，校验所有适用 SA 的 DATA 段完整保留。分立输入和融合成果的共同训练 M/O 下限全部一致。另比对原样出售两份输入与出售融合成品时的 DATA-NC 状态，71,263 对均禁售，35,886 对均无这项禁售。两类检查共 214,298 次对照，无差异。它们不比较实际分发权、直接来源清单或发生升级的步骤。

## 递归路径

- 169 个 M/O 组合均满足 W、T 各自幂等，且先 W 后 T、先 T 后 W 都等于 T。M-0 仍保留 O-RC。
- 169 个组合的 4,826,809 个有序三元组通过结合律，交换律与幂等律通过。另查包含端点及受阻情况的 512 个 DATA 融合三元组。ND 阻止改编发布，因此对 DATA 不主张普遍幂等。
- 14,365 对 M/O 组合中有 8,929 对可统一。先合并再传递时，2,430 对的 W 更强，1,197 对的 T 更强，去重后 2,808 对。仅比较 O 的 91 对中，18 对冲突，73 对兼容，后者有 9 对的 T 会增强。这与同一来源切换 W/T 顺序是两个问题。

两个独立模型分别提供权重或输出时，每行检查 169 × 169 个有序组合。假定已有相应使用权，下表只比较带入的递归条件。

| 输入路径 | 兼容 | 仅 M 冲突 | 仅 O 冲突 | 双重冲突 |
| --- | ---: | ---: | ---: | ---: |
| 权重与权重 | 21,721 | 2,394 | 3,798 | 648 |
| 权重与输出 | 24,817 | 0 | 3,744 | 0 |
| 输出与输出 | 25,519 | 0 | 3,042 | 0 |

## 复核

在仓库根目录使用 Python 3.9+ 标准库。[检查器](../tools/check.py)计算候选，[独立核验](../tools/verify.py)从标识片段构造要求集合并穷举最小上界，逐项核对正反顺序、状态及候选。任一不一致将抛出异常。

```sh
python -m unittest discover -s tools -v
python tools/check.py
python tools/verify.py
python tools/check.py --validate DIOL-0.1-BY-M-0-O-BY-STR-RC
python tools/check.py --pair DIOL-0.1-BY-SA-M-BY-OW-O-BY-STR DIOL-0.1-BY-SA-M-BY-SOW-RC-O-BY-TR --scenario fusion
python tools/check.py --paths DIOL-0.1-BY-M-0-O-BY-STR-RC
python tools/check.py --next-data O-BY-TR
python tools/check.py --check-batch O-BY-RC DIOL-0.1-BY-M-0-O-BY-TR-RC
```

同一批记录可以用于训练，但不能随包出售。下列第二条命令预期返回退出码 1。

```sh
python tools/check.py --pair DIOL-0.1-BY-NC-M-0-O-0 DIOL-0.1-BY-M-0-O-0 --scenario training
python tools/check.py --pair DIOL-0.1-BY-NC-M-0-O-0 DIOL-0.1-BY-M-0-O-0 --scenario distribution
```

`--pair` 的退出码 0 表示通过所选检查，1 表示受阻，2 表示输入错误。`--paths` 按最低承诺推演权重与合成路径，`--next-data` 根据实际 O 条件推导获准批次的最低示例。O-0 不推定授权。工具不能验证定制政策、真实来源、技术交付或法律效力。

```sh
python tools/check.py --export labels --file labels.csv
python tools/check.py --export training --file training.csv
python tools/check.py --export distribution --file distribution.csv
python tools/check.py --export fusion --file fusion.csv
```

导出拒绝覆盖现有文件。训练候选只列 M/O，融合候选使用完整标识，原样销售检查通过时返回 `keep-originals`。
