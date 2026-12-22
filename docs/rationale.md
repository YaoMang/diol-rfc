# Design rationale · 设计理由

[English specification](spec.md) · [中文规范](design.md) · [Examples](guide.md)

This page explains design choices. See the specification for the proposed rules.

## Why three paths?

A teacher may want answers to remain usable for training without asking for the tutor's weights. A researcher sharing calibration data may care most about inspecting and modifying the resulting model. Separate requirements for M and O let each ask for the freedom they value.

- DATA-SA follows shared data adaptations.
- M-RC carries both M and O through weight derivatives, including quantization.
- O-RC keeps O through both weight derivatives and training with synthetic samples.

A citation and a recursive promise solve different problems. O-BY leaves a route back from a trained model to the credited synthetic dataset and its generator. RC requires a corresponding promise about future outputs. Requiring credit for direct sources keeps manifests useful without repeatedly copying the whole graph.

## Why allow paid copies?

Charging for a copy can coexist with onward redistribution. A service selling cheap inference while quoting a prohibitive price for weights would defeat OW. The service-user rule gives a testable condition without a price ceiling. SOW additionally asks for the form the developer actually modifies. Rebuilding the training run is a separate research goal.

## 为什么要分三条路径？

分享题库的老师可能只关心学生能否拿解答继续训练。分享校准数据的研究者可能首先希望能检查和修改训练所得模型。DATA-SA 沿数据演绎传递，M-RC 沿权重衍生传递 M 和 O，O-RC 沿权重衍生和合成样本训练两条路线传递 O。各自的触发条件独立。

署名让读者从模型找到合成数据集，再找到生成模型。RC 让后续的新输出继续作出相应承诺。逐级记录直接来源可以避免每份清单重复抄录完整历史。

## 为什么允许出售权重？

付费获得副本与允许再次分发可以并存。若廉价提供推理却给权重标出天价，用户实际无法取得服务对应的模型。OW 让服务用户无需另行购买，避免制定价格上限。SOW 再要求提供开发者实际使用的修改形式。完整复现训练另行讨论。

## Design references · 设计参考

- [AGPLv3, sections 4 and 13](https://opensource.org/license/agpl-3-0) inspired paid copies and remote delivery. Its network provision addresses corresponding source for modified programs. DIOL proposes a distinct rule covering **every operator** of the same OW model, including unchanged weights.
- [GPLv3, sections 8–10](https://opensource.org/license/gpl-3-0) informed termination, reinstatement and downstream continuity. DIOL pins each version explicitly.
- [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/legalcode.en) informed the DATA vocabulary. DIOL adds training-specific conditions. Check independent licenses separately.

以上是设计参考。DIOL 自行定义模型、输出及服务的触发条件，不推定这些既有许可证自动适用于模型。
