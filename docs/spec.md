# DIOL 0.1 draft specification

[Home](../README.md) · [中文](design.md) · [Lifecycle](lifecycle.md) · [Compatibility and examples](guide.md)

**DIOL 0.1 Community Draft · draft-0.1-r4.** This English specification and the English [governance provisions](lifecycle.md) define the proposal. If a translation differs, the English text of the same version and draft snapshot prevails under [governance section 5](lifecycle.md#5-authoritative-language-and-interpretation). Examples and tools illustrate the rules. No final legal instrument has been released.

“Must” indicates a requirement, “must not” a prohibition and “may” permission under the proposal.

A licensor selects DIOL for a particular version of training material. M sets minimum requirements for the **model license**. O sets minimum requirements for the **model output license**. A model provider may offer stronger guarantees. Record the upstream requirements separately from the provider’s actual commitments. Check the applicable license terms and service contracts. A model card may link to and summarize them.

## 1. Scope, roles and declarations

### 1.1 Roles

| Role | Function in this specification |
| --- | --- |
| Licensor | Grants permission for material they have authority to license |
| Licensee | Relies on that permission for a covered activity |
| Dataset curator | Selects, prepares or organizes data and records the applicable terms and sources |
| Model developer | Trains, builds or modifies a model |
| Model provider | Distributes a model or provides external access to it, including through an API |

One party can have several roles.

### 1.2 One identifier per declaration

```text
DIOL-0.1-{DATA}-{M}-{O}
DIOL-0.1-BY-M-0-O-BY-STR-RC
```

Replace each placeholder with a complete segment from sections 3 and 6. Preserve case, order and the exact version. The compact identifier is the single authoritative field. Tools can derive structured views from it. Unversioned shorthand is for discussion only. The stand-alone endpoints take no suffixes.

| Declaration | Meaning |
| --- | --- |
| `DIOL-0.1-0` | No conditions on covered AI use. Credit is voluntary |
| `DIOL-0.1-BY-M-0-O-0` | Preserve attribution and the full declaration. No additional model or output requirements |
| `DIOL-0.1-NoAI` | No permission here for AI training, including fine-tuning and distillation |
| Missing or unrecognized | Unknown. Check the applicable terms. Do not assume either endpoint |

`DIOL-0.1-0` permits covered AI use without additional conditions. `M-0` and `O-0` impose no additional requirements in their respective segments. For instance, `O-0` alone gives no permission to train on a model’s outputs.

This draft covers text, code, media and raw data used for AI training, and the resulting models and synthetic training data. Check underlying rights to copy, modify and distribute materials separately. Retrieval, indexing, reading, ordinary translation, inference and evaluation alone fall outside the training test. NoAI addresses training only.

### 1.3 What continues downstream?

| Rule | Trigger | Requirement |
| --- | --- | --- |
| DATA-SA (ShareAlike) | Sharing an adaptation or inseparable fusion | Preserve the exact DATA segment. Combine M and O separately |
| M-RC (Recursive Compatibility) | Distributing a derivative model based on weights or providing it as a service | Preserve the minimum M and O requirements. M-RC alone does not require O-RC |
| O-RC | Deriving a model from weights or training on authorized outputs | Preserve O and its RC even with M-0. Follow section 5 for sample attribution |

Section 2 specifies when these obligations must be fulfilled.

## 2. When duties arise

Before training, check permission, NoAI and third-party terms. DATA-NC permits training for commercial projects. Private use, internal training, fine-tuning, sample generation and discarded experiments do not by themselves require publication. This includes internal company research. Keep enough records to meet the requirements if the model is later distributed or provided as a service.

| Event | Required action |
| --- | --- |
| Share data, including a cleaned or fused dataset | Check rights to distribute and adapt, ND and any prohibition on sale. Preserve attribution, original terms and any applicable SA |
| Distribute a model or provide external access, including through an API | Provide direct source attribution, supply the materials required by M and honor O for outputs obtained by users |
| Share synthetic training data | Check sharing and redistribution rights. Credit the generator where required and preserve applicable conditions |
| Publish findings, an ordinary paper, correspondence or a program alone | No automatic duty to release a model. Assess accompanying training data separately |

Internal steps cannot erase existing obligations. If an internal teacher produces samples for a student offered externally, check O-RC along the output path. M-RC alone imposes no weight requirements on a student trained solely on final outputs.

### 2.1 Pre-existing model test

Before the material influenced the computation, did the complete delivered model and its persistent inference state already exist independently? Scoring, comparing or selecting an unchanged, pre-existing whole candidate is evaluation. Using data to produce parameters, select and assemble layers, calibrate quantization, change an optimization trajectory or update a model from rewards counts as training or construction. Teacher samples used to train a student count too.

Analyze weight derivation separately. Fixed quantization can create a derivative without calibration data. When training an adapter, examine the adapter and delivered combination while respecting the unchanged base's own terms. A framework change or independent implementation of an architecture alone is outside the training test.

## 3. DATA governs the current material

All six DATA variants require attribution and permit training for commercial projects. The table assumes the necessary rights to copy, adapt and distribute. “Yes” means DATA places no prohibition on selling unchanged material. Check M for model use and O for synthetic samples.

| Segment | Sale of unchanged data | Conditions when sharing |
| --- | --- | --- |
| `BY` | Yes | Credit the source, identify the version and retain the full declaration |
| `BY-NC` | No | Preserve BY and the prohibition on selling covered material |
| `BY-SA` | Yes | Keep DATA exactly BY-SA on adaptations, preserve freedom to sell and combine M and O |
| `BY-NC-SA` | No | Keep DATA exactly BY-NC-SA on adaptations and combine M and O |
| `BY-ND` | Yes | Share only unadapted material with its original terms |
| `BY-NC-ND` | No | Share only unadapted material free of charge with its original terms |

### 3.1 NC and the scope of a contribution

Each licensor may license only what they have authority to license. Cleaning, translating, labeling, packaging or adding new material gives no automatic authority to relicense anyone else’s contribution, regardless of its proportion.

DATA-NC bars selling the covered data or profiting from paid distribution of those data. This applies to a paid bundle containing covered material or a covered adaptation even without SA, unless separately authorized. A curator may sell independently separable annotations or tools alone if entitled to do so. Buyers can obtain the source material separately. Free sharing still requires compliance with BY, ND, SA and other applicable terms. See the [worked example](guide.md).

DATA-NC alone imposes no M-NC or O-NC. It permits training for profit, selling the resulting independent weights and charging for inference, subject to actual model terms. Check any underlying data delivered with the product separately. Apply other licenses' own definitions of NC.

### 3.2 BY and direct source attribution

When sharing data, distributing a model or providing an external model service, identify each direct source that requires attribution. A machine-readable manifest in or linked from a dataset card, model card or service description suffices. Preserve the designated credit, material identifier, revision, full DIOL declaration and verifiable source reference. Pseudonyms, anonymous attribution and lossless deduplication are permitted. Version identifiers or controlled references can protect an author’s identity. No public inventory of the entire private corpus, sampling proportions or training logs is required.

| Requirement | Credit | Where to record it |
| --- | --- | --- |
| DATA-BY | Direct training materials | The dataset or trained model’s direct source manifest |
| M-BY | Each direct parent model | Attribution for a distributed or externally served derivative model |
| O-BY | The model that generated the samples | The synthetic dataset’s generation record, or the student model’s manifest for direct distillation |

If model C trains only on dataset B, C cites B and references B’s manifest. B records its own sources, including dataset A or a generator where applicable. C must also cite A if it uses A directly. There is no need to copy the entire upstream history. A curator merging data must combine direct source records. A merged identifier cannot replace them. A mirror or collection may use one index to reference the original declarations. See the [worked example](guide.md).

### 3.3 Scope of SA

Simple collections retain per-item terms. Packaging grants no new rights. When sharing an adaptation or inseparable fusion covered by ShareAlike, preserve the exact DATA segment required by each applicable SA. If the DATA requirements cannot all be met, the material cannot be shared under one declaration. Combine M and O separately, preserving existing RC. SA adds no RC.

Preserve all source terms and direct attribution even without SA. Curators may license their own independent additions separately. With the same inputs, purposes and permissions and no additional conditions, authorized fusion and separate joint training yield the same minimum M and O requirements. Direct attribution may differ. See [paths and proof](paths.md).

### 3.4 Scope of ND

Within authorized uses, ND allows internal cleaning, tokenization, deduplication, normalization and training. Unchanged copies, lossless repackaging and separable collections may be shared subject to the applicable terms. A format conversion can qualify as an unchanged copy only if it preserves the substantive content and all metadata necessary to identify, interpret and attribute the material.

Sharing an adaptation produced by correction, interpolation, relabeling, selection and restructuring, or inseparable fusion requires separate permission. This applies even when both inputs have the same ND declaration. Assess the actual material to distinguish technical conversion, substantive adaptation and independent creation. ND does not automatically apply to trained weights or independently generated samples. Check outputs that copy or adapt the material separately.

### 3.5 Other licenses

DIOL uses terminology inspired by Creative Commons (CC). Its DATA-NC rule concerns sales and paid distribution of data. Each other license has its own terms. DIOL-BY preserves the full declaration, including M and O, and requires direct source attribution when providing the model. A CC BY or CC BY-SA label alone does not express those DIOL conditions. Record the authorization actually used. A DIOL declaration cannot unilaterally change rights granted separately.

### 3.6 Attribution preferences for DIOL-0.1-0

For this endpoint, the optional `attribution` field may be `preferred` (credit requested), `discouraged` (omit a separate acknowledgment if possible), `anonymous` (credit without a name) or `unspecified` (no preference, also the default). Links and metadata may reveal identity. These preferences do not change the grant, affect compatibility or form new identifiers. Use BY for mandatory attribution. Mandatory anonymity requires separate terms.

```yaml
license: DIOL-0.1-0
attribution: preferred
display_name: Alice
```

## 4. M sets minimum model licensing requirements

`M-0` does not require access to weights. The following requirements apply to distribution and external service within the commercial scope in section 6.

### 4.1 M-BY · Model attribution

For every non-zero M segment, the model license must require attribution when an authorized derivative model is distributed or offered as a service. Credit each direct parent model with its revision, terms and verifiable source. Without RC, this direct attribution remains due, but the derivative need not impose the same obligation on the next generation. M-BY alone grants no right to access, modify or distribute weights.

### 4.2 M-BY-OW · Open Weights

OW includes M-BY.

Recipients must be able to obtain the corresponding weights, configuration and necessary inference components, keep copies, run locally, continue running independently after provider shutdown without remote authentication, and redistribute unchanged copies, including for free.

A distributor may charge for copies. **Every operator of the same model** must prominently offer each actual external service user the corresponding weights at no extra cost. Inference fees and working mirrors are allowed. No global public download is required. A lower-precision substitute for the served version is insufficient.

Lossless conversion, sharding and byte-order changes that preserve logical tensors, architecture and necessary information count as unchanged copies. Parameter changes, lossy conversion, quantization, pruning and fine-tuning create derivatives. OW permits additional terms on purposes, modification or derivative release subject to the stated rights and commercial scope.

### 4.3 M-BY-SOW · Standard Open Weights

In addition to OW, allow study, architecture changes, quantization, pruning, fine-tuning, continued pretraining, merging, distribution of modifications and service provision. Apart from the explicit commercial dimension, no restrictions based on identity, industry, research field, purpose or competition are allowed. Attribution, preservation of terms and compatible reciprocal openness may be required.

Supply the **preferred form for modification** actually used for maintenance and development. Include readable weights, architecture, configuration, applicable tokenizer, necessary operators and sufficient implementation or documentation for independent implementation, modification and further training. Provide usable parsing information or tools for custom formats. An opaque runner alone fails. INT4 alone fails when development uses BF16. Native low-precision development can qualify. Reproducing pretraining from scratch and disclosing all original data, mixtures, scripts or hyperparameters are outside these requirements.

### 4.4 Unchanged copies and derivative models

Unchanged copies and services using them retain the same guarantees with or without RC. The actual model terms govern independent downstream derivatives in the absence of RC. A developer remains responsible for the result delivered from direct use of the data, even after a last-minute parameter edit.

The model provider must include the requirements below in the model license. They apply when an authorized derivative of the weights is distributed or offered as a service. Even with M-0, any permission to derive models must preserve O-RC.

| RC on M | RC on O | Next M | Next O |
| --- | --- | --- | --- |
| No | No | No requirement | No requirement |
| Yes | No | Keep M | Keep O without adding RC |
| No | Yes | No requirement | Keep O including RC |
| Yes | Yes | Keep M | Keep O including RC |

Keep the promised level, commercial scope and existing recursion. Compatible upgrades are allowed. RC alone grants no right to modify or distribute derivatives. Students trained solely from final outputs follow section 5. M-RC alone imposes no weight requirement on those students. A quantizer may link to accessible corresponding upstream materials and provide its changes and necessary conversion instructions.

## 5. O sets minimum output licensing requirements

O covers synthetic samples generated or organized for training, including online distillation from final answers. Consider purpose, organization and actual use. Volume alone is inconclusive. A user who has their own manuscript translated decides how to publish it. DIOL does not require attaching O conditions to that manuscript. Assess any accompanying synthetic training dataset separately.

### 5.1 Required output terms

| Level | Required output terms |
| --- | --- |
| `O-0` | No additional requirement. Check the applicable license terms |
| `O-BY` | Training may be withheld. Where authorized, record generator, version and policy, and require DATA-BY on the synthetic training dataset. Distillation from final answers credits the generator directly |
| `O-BY-TR` | Training Rights add saving, copying, cleaning, labeling, mixing, pretraining, fine-tuning, distillation, retaining and running the trained model. Permit stronger and competing models. For samples already obtained, providers must not impose training limits on volume, compute, architecture or capability. Sample redistribution can be restricted and a data license prescribed if these guarantees survive |
| `O-BY-STR` | Standard Training Rights add sharing and onward redistribution of raw and processed samples, further training and provision of competing models. A provider cannot dictate a complete dataset license, DATA-SA or an M condition. O reciprocity is permitted |

TR and STR must respect user control and disposition of lawfully obtained outputs to the extent within the provider's authority. No compulsory total assignment or exclusive provider control. Check third-party rights separately. A curator may set terms for independent annotations or arrangement while preserving the original sample rights. No forced publication of private collections. Prices, quotas, moderation and rate limits are separate from rights over obtained samples.

### 5.2 From the actual output policy to the next dataset

Check permission first. The table and `--next-data` give one minimum example. The curator chooses a compatible declaration within the applicable permissions and conditions. Both O-BY and O-BY-TR give the same minimum example for an authorized batch. Only the latter guarantees training.

Each O-BY level requires both generator attribution and a DATA segment containing BY on the synthetic training dataset. `DIOL-0.1-0` cannot meet that requirement. The curator may remain anonymous. DATA-BY lets the next model identify the dataset. The generation record identifies the generator. O-0 adds no dataset requirements.

| Actual commitment | Minimum example for an authorized synthetic batch |
| --- | --- |
| `O-BY`, `O-BY-TR` or `O-BY-STR` | `DIOL-0.1-BY-M-0-O-0` |
| `O-BY-NC`, `O-BY-TR-NC` or `O-BY-STR-NC` | `DIOL-0.1-BY-NC-M-0-O-0` |
| `O-BY-RC` | `DIOL-0.1-BY-M-0-O-BY-RC` |
| `O-BY-TR-RC` | `DIOL-0.1-BY-M-0-O-BY-TR-RC` |
| `O-BY-STR-RC-NC` | `DIOL-0.1-BY-NC-M-0-O-BY-STR-RC-NC` |

RC on O preserves the minimum output terms actually promised, including recursion and commercial scope. M-0 in these examples leaves the next M choice open. O never creates DATA-SA. Without RC, original terms still govern existing samples, while new outputs need not carry that O policy. Intermediate teachers, online response distillation and third-party transfers preserve applicable duties. Private batches can remain private. Sample-specific restrictions do not automatically extend to independently generated new samples.

## 6. Segment syntax and commercial terms

Choose one M and one O. Each non-zero base takes exactly one suffix from the last row, including the empty choice.

| Segment | Values |
| --- | --- |
| Stand-alone zero segments | `M-0` or `O-0` in their respective positions, without suffix |
| Non-zero M bases | `M-BY`, `M-BY-OW`, `M-BY-SOW` |
| Non-zero O bases | `O-BY`, `O-BY-TR`, `O-BY-STR` |
| Suffixes | empty, `-NC`, `-RC`, `-RC-NC` |

| Suffix | Non-zero M | Non-zero O |
| --- | --- | --- |
| Empty | Provider chooses full, restricted or noncommercial terms | Provider may set sample sale terms within the base guarantees |
| `-NC` | Noncommercial model use only | No sale of samples. Require DATA-NC on the batch |
| `-RC` | Maintain commercial freedom recursively | Maintain commercial freedom recursively |
| `-RC-NC` | Maintain noncommercial model use recursively | Preserve the prohibition on selling samples across generations |

For a common declaration, combine M and O separately. Within each segment, use the highest required level (0, BY, BY-OW, BY-SOW for M and 0, BY, BY-TR, BY-STR for O), retain any required RC and satisfy every applicable commercial condition. A zero segment adds no requirements. If the conditions conflict, there is no common declaration for that use. Check the provider’s actual terms separately.

Without a suffix, the provider may allow commercial use, restrict it or choose NC within the base guarantees. RC alone protects commercial use and conflicts with NC on that axis. The single option `-RC-NC` preserves an NC requirement from the outset. M-RC carries O along weight derivatives without adding RC to O.

For example, `O-BY-TR` requires training rights, including for competing models. Actual terms may meet `O-BY-TR-NC` and bar sample sales. Under `O-BY-RC`, check training permission separately. An authorized batch must credit the generator, retain DATA-BY and require at least `O-BY-RC`. Neither DATA-NC on the covered samples nor NC on the next O is compatible. RC alone adds no redistribution right.

Commercial terms must preserve the base guarantees. A nonrecursive SOW provider may price commercial deployment by revenue. It cannot use that fee to block noncommercial research, modification, unchanged redistribution or corresponding weights for actual service users. Organizational identity alone does not establish commercial use. Assess service prices separately. M-NC governs model use. O-NC bars selling the resulting samples and requires DATA-NC on their batch even without RC. Without O-RC the restriction does not automatically reach independently generated new samples. O-BY alone guarantees neither training nor distribution rights. An NC on samples adds no M-NC to the student.

There are 6 × 13 × 13 + 2 = 1,016 identifiers. See [compatibility](guide.md) and [audit](audit.md).

## 7. Open questions

How should cost recovery for media or bandwidth and bundles of data and services be distinguished from selling the data?

Classify distillation from hidden states, gradients and logits separately. The tested T path uses final outputs. Whether a batch is written to disk does not determine the path.

- How do underlying software and content licenses interact with DATA? Who can grant each permission, including for third-party material?
- How should external service be defined for related companies, contractors, embedded deployments and routing across model versions?
- How can users verify that a manifest matches a model while protecting anonymous authors, private inputs and restricted materials?
- How should retrospective collection of ordinary conversations, mixed synthetic datasets and reward signals be assessed?
- Where does ND draw the line for separate correction files, reversible conversion and excerpts? How should ambiguous revisions be handled?
- Should full training reproducibility be a separate future requirement?
