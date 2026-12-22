# Fusion and recursion · 融合与递归

[Specification](spec.md) · [中文规范](design.md) · [Audit](audit.md) · [Run the verifier](../tools/verify.py)

## 1. Fusion equivalence · 融合等价性

Alice and Bob want the same DATA terms but different guarantees for models and outputs. Alice 和 Bob 均选 BY-SA，分别关注输出训练自由与权重开放。

| Source | Identifier |
| --- | --- |
| Alice | `DIOL-0.1-BY-SA-M-BY-OW-O-BY-STR` |
| Bob | `DIOL-0.1-BY-SA-M-BY-SOW-RC-O-BY-TR` |
| Fused dataset C · 融合数据集 | `DIOL-0.1-BY-SA-M-BY-SOW-RC-O-BY-STR` |

```mermaid
flowchart TD
    A["Alice · BY-SA"] -->|Fusion| C["C · BY-SA<br/>M-BY-SOW-RC<br/>O-BY-STR"]
    B["Bob · BY-SA"] -->|Fusion| C
    A -->|Joint training| D["Model D · cites A and B"]
    B -->|Joint training| D
    C -->|Training| E["Model E · cites C"]
    D --> P["Same requirements<br/>M-BY-SOW-RC · O-BY-STR"]
    E --> P
```

Let P extract the minimum M and O requirements, F denote the minimum declaration for a permitted inseparable fusion and ⊕ combine compatible requirements. For the same materials, purpose and authorization, with no new conditions,

**P(F(A, B)) = P(A) ⊕ P(B).**

SA fixes DATA only. On each model axis take the higher level, preserve any existing RC, and satisfy both commercial requirements. This is the same calculation used for separate inputs. Repeating it gives the same result for any valid grouping by associativity. Neither SA nor fusion invents RC. In the example, M-RC carries STR along weight derivatives without turning it into O-RC. Keep both original declarations in C's manifest.

P 取出 M/O 下限，F 表示合法实质融合时的最低声明，⊕ 表示兼容合并。对同一批贡献、同一用途和同一授权，不加新条件时，SA 只固定 DATA。M、O 各取较高等级、保留已有 RC 并满足双方的商业范围。分立输入采用同一合并运算，结合律使结论可推广至任意合法分组。示例中的 M-RC 让权重衍生者保留 STR，但不会新增 O-RC。D 直接署名 A 和 B，E 署名 C，再经 C 引用 A 和 B。

**Limits · 边界**　ND may block fusion even when joint training is allowed. A curator's additional terms, a different subset, or a new grant can change the result. The identity compares obligations only. 权限不足、ND 或 SA 冲突时，不能倒推融合获准。新增贡献与条款、删减来源或更换授权后须重算。等价不涉及模型参数、许可文本或直接署名表相同。

DATA-NC survives fusion even without SA. For example, BY-NC plus BY yields BY-NC. It bars selling the covered data and leaves the model requirements unchanged. Check authority to distribute separately.

即使没有 SA，DATA-NC 也随受限材料保留。例如 BY-NC 和 BY 融合得到 BY-NC。禁售条件不改变模型下限，分发权另查。

## 2. One model, two operations · 同一模型的两种后继操作

Assume authorized actions, minimum commitments, no new sources and no extra conditions. W extracts the recursive requirements for a **derivative model based on weights** distributed or offered as a service. T extracts the requirements for a student trained **only on final outputs**. T includes the synthetic batch even for online training. Direct attribution, sample terms and permitted purposes are checked separately.

以下假设各步均获准，每代仅承诺最低条件，无新增来源或额外承诺。W 表示基于权重的衍生模型在分发或对外提供服务时须延续的最低要求，T 表示只用最终输出训练学生模型的递归下限。在线蒸馏不要求另发数据集。直接署名、具体许可及原始样本使用范围始终另查。

| Profile x | W(x) | T(x) |
| --- | --- | --- |
| Neither RC · 均无 | 0, 0 | 0, 0 |
| M-RC only | M, O | 0, 0 |
| O-RC only | 0, O | 0, O |
| Both · 均有 | M, O | 0, O |

```mermaid
flowchart TD
    A["Model A<br/>M-BY-SOW-RC · O-BY-STR-RC"]
    A -->|W · fine-tune| B["Model B<br/>M-BY-SOW-RC · O-BY-STR-RC"]
    A -->|Generate| SA["Batch A · DATA-BY<br/>M-0 · O-BY-STR-RC"]
    SA -->|T · train| C["Model C<br/>M-0 · O-BY-STR-RC"]
    B -->|W| D["Model D · WW<br/>M-BY-SOW-RC · O-BY-STR-RC"]
    B -->|Generate| SB["Batch B · DATA-BY<br/>M-0 · O-BY-STR-RC"]
    SB -->|T| E["Model E · WT<br/>M-0 · O-BY-STR-RC"]
    C -->|W · O-RC survives| F["Model F · TW<br/>M-0 · O-BY-STR-RC"]
    C -->|Generate| SC["Batch C · DATA-BY<br/>M-0 · O-BY-STR-RC"]
    SC -->|T| G["Model G · TT<br/>M-0 · O-BY-STR-RC"]
    classDef batch fill:#dbeafe,stroke:#2563eb,color:#172554
    class SA,SB,SC batch
```

**W(W(x)) = W(x), T(T(x)) = T(x), W(T(x)) = T(W(x)) = T(x).**

W preserves O-RC even when M is zero. T removes recursive weight requirements and keeps only an already recursive O. Applying W again cannot erase that O. A model contributing both weights and samples gives W(x) ⊕ T(x) = W(x). No identity grants rights to obtain weights or train on outputs.

W 在 M 为零时也保留 O-RC。T 不传递 M，只保留带 RC 的 O。后续 W 不再消除它。同一模型同时贡献权重和输出时，W(x) ⊕ T(x) = W(x)。例如 C 可以不开放权重，若授权衍生则须保留 O-RC。原样转换权重仍按原模型许可处理。

**Which RC applies? · 哪一段有 RC？** With `M-BY-RC-O-BY-STR`, W retains STR and its open choice of sale terms. A second teacher's T can add `O-BY-TR-RC-NC`. Together they require `M-BY-RC-O-BY-STR-RC-NC`. Changing the first O to `O-BY-STR-RC` makes the combination fail on O.

`M-BY-RC-O-BY-STR` 沿 W 保留 STR，也保留样本销售条件的选择空间。若另一教师沿 T 传来 `O-BY-TR-RC-NC`，两路可以合并为 `M-BY-RC-O-BY-STR-RC-NC`。若第一位教师的 O 改为 `O-BY-STR-RC`，两路在 O 上冲突。

## 3. Multiple sources · 多个来源

The identities above do not imply that projecting each source and then merging always equals merging first. Assume both teachers permit the intended training and adopt only their minimum commitments. For `O-BY-RC` and `O-BY-TR`, one teacher committing to `O-BY-TR-RC` carries TR into its student's O. Two separate teachers pass on only `O-BY-RC` as a shared minimum requirement. Both batches still require attribution.

单模型路径恒等式不保证先合并再传递和先传递再合并等价。假定两位教师均允许相应训练且只采用最低承诺。上例一个教师作出统一承诺后，TR 也递归。两个独立教师先分别生成样本时，后继共同下限只有 O-BY-RC。两批样本都须保留生成来源。

Weight derivation and final responses are the endpoints modeled here. Classifying hidden states, gradients and logits remains open. 落盘与否不决定蒸馏归类。中间特征、梯度和 logits 的边界仍待讨论。
