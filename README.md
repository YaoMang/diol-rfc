# DIOL · Data I/O License

**0.1 Community Draft** · [简体中文](README.zh-CN.md) · [Specification](docs/spec.md) · [Worked examples](docs/guide.md)

> I’m happy for others to train AI on my data. I don’t want them to keep the resulting model closed.

If my only choices are “allow training” and “prohibit training,” which do I pick? A switch like `ai-train` in [Content Signals](https://blog.cloudflare.com/content-signals-policy/) lets me say yes or no. I need to say more. **When someone offers the model as a service, I want access to the weights so I can run, study and modify it on my own hardware.**

Even when authors spell out their terms, that information can get lost along the way. [An audit of over 1,800 text datasets](https://mitsloan.mit.edu/ideas-made-to-matter/bringing-transparency-to-data-used-to-train-artificial-intelligence) found that license information was missing in more than 70% of cases. An author’s work may end up in training without the author getting credit or a way to run the model independently.

## Who gets to use AI to research the next generation of AI?

[Anthropic says](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) it uses ClaudeBot to collect public web content for possible use in training. On December 18, 2026, [Anthropic announced](https://www.anthropic.com/news/expanding-safeguards-ai-research) that, for safety reasons, its next Opus model would block requests for research on LLM pretraining by default, regardless of model size. It also said it had changed how it trains publicly released models to slow their progress on LLM research and development. Its internal research models are exempt from these limits.

Can users tell when a restriction applies? In the same announcement, Anthropic acknowledged that a safeguard introduced in June had weakened responses without notifying affected users. It later switched to a visible fallback to an earlier model. Anthropic said users would see the new blocks announced in December.

The authors of [MIT + NO CLAUDE (MITNC)](https://github.com/the-shop/mitnc) cited that announcement when they excluded Anthropic from their license. DIOL aims to let authors offer every developer the same reciprocal terms. **If you train a model on the research I share, I want to use that model to advance my own research, too.**

## Saying yes to training on reciprocal terms

DIOL lets authors attach a one-line declaration to **training material** that sets conditions for attribution, model access and reuse of outputs. For example, I want credit for my work and open weights whenever someone distributes the model or a weight derivative, or offers either as a service.

```text
DIOL-0.1-BY-M-BY-SOW-RC-O-0
```

| Segment | What I ask for |
| --- | --- |
| `BY` | Credit direct training sources and preserve their full license declarations. |
| `M-BY-SOW-RC` | Let recipients and service users obtain, modify and redistribute the corresponding weights. Credit direct parent models and preserve these guarantees for weight derivatives. |
| `O-0` | I set no additional conditions on the use of model outputs. |

Open weights let users run and modify the released model independently of the hosted service. They do not guarantee that it matches the capabilities of a provider’s internal research model.

**Can users take the model’s outputs and train a competitor that could replace it?** That’s a separate choice. Replacing `O-0` with `O-BY-STR-RC` requires providers to allow users to redistribute synthetic training samples and train competing models. Each generation must credit its source models and preserve these output rights for the next generation. A model trained solely on outputs inherits no open-weight requirement through this route.

**Status** · DIOL is a community proposal. No final legal text has been released. The English [specification](docs/spec.md) and [governance provisions](docs/lifecycle.md) are authoritative for the same version and draft snapshot. Translations, examples and tools aid interpretation. See [language and interpretation](docs/lifecycle.md#5-authoritative-language-and-interpretation).

**Repository licenses** · [MIT](LICENSES/MIT.txt) covers code. [CC BY 4.0](LICENSES/CC-BY-4.0.txt) covers original documentation, including the DIOL draft text. The [experimental DIOL-BY declaration](LICENSE) is voluntary and adds no license conditions.

## Request for comments

**Discussion only.** We welcome questions, counterexamples and translation reports in [Issues](https://github.com/YaoMang/diol-rfc/issues). We are not accepting external pull requests or material for inclusion. No contributor agreement is required for discussion. See [how to give feedback](CONTRIBUTING.md).

Review [draft-0.1-r4](CONTRIBUTING.md) with a concrete example. Can a permitted fusion change the minimum model or output requirements for joint training? How would you classify distillation using logits? Include the snapshot or commit in your report. The identifiers below illustrate the proposal only.

## Choose a starting point

| Goal | Draft identifier |
| --- | --- |
| Allow covered AI use without conditions | `DIOL-0.1-0` |
| Require attribution only | `DIOL-0.1-BY-M-0-O-0` |
| Allow training a commercial model while barring sales of the data | `DIOL-0.1-BY-NC-M-0-O-0` |
| Limit model use to noncommercial purposes | `DIOL-0.1-BY-M-BY-NC-O-0` |
| Preserve the exact DATA segment on shared adaptations or inseparable fusions and combine M and O separately | `DIOL-0.1-BY-SA-M-0-O-0` |
| Allow training and limit shared data to unchanged copies | `DIOL-0.1-BY-ND-M-0-O-0` |
| Credit direct parent models when distributing or serving a derivative model | `DIOL-0.1-BY-M-BY-O-0` |
| Require modifiable weights while leaving commercial terms open | `DIOL-0.1-BY-M-BY-SOW-O-0` |
| Let users run, modify and share weights across generations | `DIOL-0.1-BY-M-BY-SOW-RC-O-0` |
| Preserve generator attribution across authorized training generations without guaranteeing training rights | `DIOL-0.1-BY-M-0-O-BY-RC` |
| Guarantee training without requiring sample redistribution | `DIOL-0.1-BY-M-0-O-BY-TR` |
| Preserve this training guarantee and generator attribution across generations | `DIOL-0.1-BY-M-0-O-BY-TR-RC` |
| Allow users to redistribute samples, train and offer competing models | `DIOL-0.1-BY-M-0-O-BY-STR` |
| Preserve these output guarantees across generations | `DIOL-0.1-BY-M-0-O-BY-STR-RC` |
| Withhold training permission | `DIOL-0.1-NoAI` |

A missing declaration means unknown. Every formal declaration pins one version. The compact identifier is machine-readable.

**Commercial terms.** DATA-NC bars sales of the covered data, including paid bundles that still contain them. It permits training for commercial projects. M-NC limits model use. O-NC bars selling the resulting samples and carries DATA-NC into the next batch. M and O use the same suffix rules. Without a suffix, commercial terms are open within the base guarantees. RC protects commercial use of granted rights recursively, even for O-BY-RC. RC-NC preserves the corresponding restriction instead. O-BY-RC alone grants no training right.

## Read and test

- [Fusion equivalence and recursive paths](docs/paths.md) shows what survives a weight derivative, a synthetic training run or both.

- [Specification](docs/spec.md) and [grant lifecycle](docs/lifecycle.md) define the proposed requirements.
- [Compatibility, examples and audit](docs/guide.md) follows a synthetic dataset through two model generations.
- [Design rationale](docs/rationale.md) explains why the three paths differ.
- [Discussion guide](CONTRIBUTING.md) explains how to report a problem and reproduce the checks.

```sh
python tools/check.py --next-data O-BY-STR-RC
python -m unittest discover -s tools -v
python tools/check.py
python tools/verify.py
```

Python 3.9+ with no third-party packages. The [checker](tools/check.py) compares 1,016 draft identifiers across joint training, dataset fusion and the DATA-NC check for paid distribution. The [verifier](tools/verify.py) independently checks combined requirements, fusion and recursion. It cannot verify actual contracts, training history or access to weights.
