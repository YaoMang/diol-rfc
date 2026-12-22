# Discussing DIOL · 参与讨论

[Home](README.md) · [中文首页](README.zh-CN.md) · [Governance](docs/lifecycle.md) · [治理](docs/lifecycle.zh-CN.md)

## Discussion only · 目前仅征求意见

**We welcome questions and review in [Issues](https://github.com/YaoMang/diol-rfc/issues). We are not accepting external contributions for inclusion in the repository during this early RFC.** Please describe the problem in an issue or comment. Do not send pull requests, patches, replacement clauses, translations, tests, datasets or other material for incorporation, even as an issue attachment.

**欢迎通过 [Issues](https://github.com/YaoMang/diol-rfc/issues) 提问和评议。当前 RFC 处于早期讨论阶段，暂不接收外部贡献入库。** 请在议题或评论中描述问题。请勿提交 PR、补丁、拟直接采用的条文、译稿、测试、数据集或其他供项目收录的材料，也请勿通过议题附件提交。

Discussion requires no contributor agreement. The project does not treat a comment as consent to relicense it or incorporate it into the repository. The [existing licenses](LICENSE) and any permissions already granted remain unchanged.

参与讨论无须签署贡献协议。项目不会把评论视为同意将其收入仓库或另行许可。[现行仓库许可](LICENSE)及已经授予的权利保持不变。

## How to report a problem · 如何反馈

Use a small hypothetical case. Identify the draft snapshot or commit, the relevant section or identifier, the action and the result you expect. Explain where the text or checker leads to a different result. For a translation issue, link to both passages and describe the difference. Leave out private training data and confidential material.

请用简短的假设情形说明问题，注明讨论稿快照或提交、相关章节或标识符、具体行为和预期结论。指出文本或检查器在哪一步得出不同结果。若涉及翻译，请链接至两处原文并说明差异。请勿提供私有训练数据或保密材料。

> If a school trains a model using a BY-NC dataset and charges for inference without supplying the dataset, which segment governs the fee?
>
> 学校用 BY-NC 数据集训练模型，只提供收费推理服务，不向用户交付数据集。该查哪个片段来判断能否收费？

## Maintainer practice · 维护者处理方式

Maintainers may use issues to identify problems and evaluate ideas. They write the project’s text, examples, code and tests independently. Do not merge external pull requests or copy submitted material into the repository. If someone sends a patch, invite them to describe the problem in an issue instead. A future opening for contributions requires a separate announcement and published terms. It will not retroactively enroll past participants.

维护者可通过议题了解问题、评估思路，自行撰写条文和示例、实现代码及测试。请勿合并外部 PR 或把来稿复制入库。收到补丁时，可邀请对方在议题中描述问题。未来如开放外部贡献，项目将另行公告并公布适用条款。此前参与讨论的人不会自动成为授权方。

## draft-0.1-r4

The English [specification](docs/spec.md) and [governance provisions](docs/lifecycle.md) are authoritative for this snapshot. Compare translations at the same commit. See [section 5](docs/lifecycle.md#5-authoritative-language-and-interpretation).

本快照以[英文规范](docs/spec.md)和[英文治理条款](docs/lifecycle.md)为准。请对照同一提交的译文，详见[第 5 节](docs/lifecycle.zh-CN.md#5-权威语言与解释)。

Cite the snapshot or commit you tested. The `0.1` inside an example identifier describes the draft grammar. DIOL identifiers in examples do not grant rights.

请标明核对的快照或提交。示例标识中的 `0.1` 表示讨论稿的语法版本。示例中的 DIOL 标识本身不授予权利。

When changing a rule, maintainers update the authoritative English text and project-maintained translations together. Keep section numbers aligned, update examples and tests, and record the effect on existing combinations. Flag ambiguity in the English text for review.

修改规则时，维护者同步更新英文权威文本和项目维护的译本，保持章节编号一致，更新相应示例和测试，并记录对既有组合的影响。英文原文有歧义时须提交审议。

```sh
python -m unittest discover -s tools -v
python tools/check.py
python tools/verify.py
```

Before any formal release, review legal language and authority, check the two texts against each other, publish change and compatibility notes, and record an explicit decision.

正式发布前需核对授权依据与法律文本、双语一致性、变更说明及兼容性分析，并明确作出发布决定。
