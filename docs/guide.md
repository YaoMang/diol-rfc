# Combining sources and checking a release

[Home](../README.md) · [Specification](spec.md) · [中文兼容规则](compatibility.md) · [中文案例](examples.md) · [核查明细](audit.md)

This guide illustrates the [English specification](spec.md) and [governance provisions](lifecycle.md) for draft-0.1-r4. A compatible pair means that at least one standard declaration can satisfy both sets of requirements under the stated assumptions. Verify actual permissions, agreements and files separately.

## 1. Work out what is being combined

1. For each input choose one complete authorization covering the activity. Preserve it. An alternative license can resolve a conflict. Missing terms require review.
2. Apply all selected sources together. Zero is neutral. NoAI blocks a training plan relying on that declaration. Removing the file after training does not remove its contribution.
3. In a collection, preserve individual permissions and credits. Ask what would remain independently identifiable if one contributor's work and its derivatives were removed. A shared Parquet file alone does not create ShareAlike obligations across independent records.
4. For inseparable adapted data offered for training, check ND and SA before merging model requirements. For joint training, check training rights and both model requirements independently of any publication of the dataset. Private experiments do not trigger delivery.
5. Check the proposed model terms against the result. Preserve each direct source and record the chosen authorization. A combined label cannot replace the manifest.

Compatibility asks whether any policy could satisfy both declarations. Compliance asks whether the provider’s actual policy does. For example, STR satisfies TR when all other requirements agree. A policy prohibiting sample redistribution may meet TR but cannot meet STR.

### DATA for inseparable adaptations

Assume permission for the underlying activities. ND blocks sharing an adaptation, even when both inputs have identical labels. Internal preprocessing may still be allowed. Independent collections skip this table. Zero abbreviates the standalone endpoint.

| A / B | 0 | BY | BY-NC | BY-SA | BY-NC-SA |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | BY | BY-NC | BY-SA | BY-NC-SA |
| BY | BY | BY | BY-NC | BY-SA | BY-NC-SA |
| BY-NC | BY-NC | BY-NC | BY-NC | conflict | BY-NC-SA |
| BY-SA | BY-SA | BY-SA | conflict | BY-SA | conflict |
| BY-NC-SA | BY-NC-SA | BY-NC-SA | BY-NC-SA | conflict | BY-NC-SA |

BY-SA preserves freedom to sell the adapted dataset. BY permits a compatible BY-NC fusion with an NC source. BY-SA and BY-NC conflict on a unified adaptation. They can still train the same commercial model if the underlying grants and M/O allow it.

### What exactly does Bob sell?

Alice supplies records under `DIOL-0.1-BY-NC-M-0-O-0`. Bob adds independently authored labels under `DIOL-0.1-BY-M-0-O-0`. Assume permission to adapt and share for free, with no other constraints.

| Delivery | Result |
| --- | --- |
| Free release of a cleaned, inseparable dataset | Keep both sources and their declarations. The minimum fused label is `DIOL-0.1-BY-NC-M-0-O-0` |
| Sale of the bundle or cleaned data containing Alice's covered contribution | Blocked by DATA-NC even if Bob did 99% of the work. Only a party with authority can change Alice's terms |
| Sale of Bob's independent labels, index or software alone | Possible if no covered material or covered adaptation is included. Buyers obtain Alice's data separately |
| Sale of independent weights or a paid inference service | Possible under these assumptions. Retain direct source credits |

BY-NC-SA would also require the adapted dataset to retain BY-NC-SA. BY-NC-ND would block even a free release of the adapted records. Conversely, `DIOL-0.1-BY-M-BY-NC-O-0` restricts commercial use of the model while placing no NC restriction on selling the original data.

Try both checks on the same inputs. The first returns `direct M-0-O-0`. The second returns `NC blocked` with exit code 1.

```sh
python tools/check.py --pair DIOL-0.1-BY-NC-M-0-O-0 DIOL-0.1-BY-M-0-O-0 --scenario training
python tools/check.py --pair DIOL-0.1-BY-NC-M-0-O-0 DIOL-0.1-BY-M-0-O-0 --scenario distribution
```

### Minimum model and output requirements

Take the higher level on each axis and retain RC if either source requires it. Check commercial scope separately on each axis.

M progresses from 0 to BY to BY-OW to BY-SOW. O progresses from 0 to BY to BY-TR to BY-STR. A zero segment adds no requirements. Both segments use this table for non-zero levels. An empty suffix leaves commercial terms open within the base guarantees. NC restricts model use on M and sample sales on O.

| Suffix | Empty | NC | RC | RC-NC |
| --- | --- | --- | --- | --- |
| Empty | Empty | NC | RC | RC-NC |
| NC | NC | NC | Conflict | RC-NC |
| RC | RC | Conflict | RC | Conflict |
| RC-NC | RC-NC | RC-NC | Conflict | RC-NC |

`M-BY-OW-RC-NC` plus `M-BY-SOW` gives `M-BY-SOW-RC-NC`. Change the second input to `M-BY-SOW-RC` and the commercial scopes conflict. `O-BY-TR` plus `O-BY-STR-RC` gives `O-BY-STR-RC`. Terms forbidding redistribution must change before the model provider can claim STR.

`O-BY-TR` and `O-BY-STR-NC` combine as `O-BY-STR-NC`. Training and free redistribution remain protected. `O-BY-RC` conflicts with `O-BY-TR-NC` even though attribution alone grants no training right. `O-BY-RC-NC` and `O-BY-STR` combine as `O-BY-STR-RC-NC`.

SA preserves the exact DATA segment on shared adaptations and inseparable fusions. Combine M and O separately to find the minimum compatible requirements. See [fusion equivalence and recursive paths](paths.md) for a worked example.

Jointly train on `O-BY-RC` and `O-BY-TR` and adopt one profile. The resulting `O-BY-TR-RC` commits the next generation to TR. If two separate teachers generate authorized samples first, only the first teacher passes on an O requirement, `O-BY-RC`. The student cites its immediate sources. Both synthetic datasets retain DATA-BY. Reordering inputs changes nothing. Changing the training path can change obligations.

## 2. Follow one release

A teacher shares a problem bank with `DIOL-0.1-BY-M-0-O-BY-STR-RC`. A company trains Tutor A and charges for inference. It can keep A's weights private. Its public model card links to a direct training manifest, a model license and output terms covering onward redistribution and training competitors.

A student collects original answers and publishes an anonymous batch. The YAML examples use a shared convention for illustration. Only `license` holds the DIOL declaration. No particular metadata format is mandated.

- `id` and `version` identify the material. `attribution` is the requested credit, or `anonymous` for an anonymous credit. The optional preference for the zero endpoint has a separate meaning in [section 3.6](spec.md#36-attribution-preferences-for-diol-01-0).
- `source` identifies the material’s source. `manifest` points to the direct sources of the object where it appears.
- `generated_by` records the generator, its version and the applicable `output_policy`. A model card lists its direct inputs under `training_sources`.

```yaml
id: example:answers
version: "07"
attribution: "anonymous"
source: https://example.org/answers/07
license: DIOL-0.1-BY-M-0-O-BY-STR-RC
generated_by:
  model: example:tutor-a
  version: "1.2"
  output_policy: https://example.org/tutor-a/1.2/outputs
  manifest: https://example.org/tutor-a/1.2/sources
```

A lab uses only the batch for Student B. Its model card can point to the batch without copying A's entire training history.

```yaml
model: example:student-b
version: "2"
model_license: https://example.org/student-b/2/model
output_policy: https://example.org/student-b/2/outputs
training_sources:
  - id: example:answers
    version: "07"
    attribution: "anonymous"
    source: https://example.org/answers/07
    license: DIOL-0.1-BY-M-0-O-BY-STR-RC
    manifest: https://example.org/answers/07/sources
```

O imposes no weight requirements on B. If the teacher instead chose O-BY-STR without RC and A adopted that minimum, the batch could use `DIOL-0.1-BY-M-0-O-0`. The rights already granted for the original samples still apply. B may choose new output terms. If B also directly used the problem bank, it must list that source too.

A source requiring only O-BY-STR also allows A to choose O-BY-STR-RC-NC. In that case, the minimum batch would be `DIOL-0.1-BY-NC-M-0-O-BY-STR-RC-NC`. The student can redistribute samples free of charge and train a commercial model B. B must carry the same O guarantees, including the prohibition on selling its samples. This adds no M-NC.

### Check the curator's choice

Use `--next-data` for one minimum example. Use `--check-batch` for a proposed declaration, with the generator's actual O commitment. Assume permission for the intended training and sharing. Run this check for each generator on the material it covers, including after fusion. A dataset identifier alone cannot reveal the generator's policy.

```sh
python tools/check.py --check-batch O-BY DIOL-0.1-BY-NC-M-0-O-BY-RC
python tools/check.py --check-batch O-BY-RC DIOL-0.1-BY-NC-M-0-O-BY-RC
```

The first command returns `compatible` for the O requirements alone. Check separately that the applicable terms permit the sale restriction. The second returns `blocked incompatible DATA-NC` (exit 1). The batch preserves the next O but restricts sales of the protected samples. One compatible choice is `DIOL-0.1-BY-M-0-O-BY-RC`. Check independent annotations separately.

## 3. Cases to test

| Case | Expected result |
| --- | --- |
| A trainer sells OW weights and a buyer serves the unchanged model | Copies may cost money. Every actual service user can get the corresponding weights without paying extra, even absent RC |
| An independent buyer quantizes under a permissive OW license | Without RC, check the actual license. A direct trainer cannot evade its own duties with a parameter edit |
| A team tests three frozen checkpoints, then assembles a fourth from the best layers | Scoring existing models is evaluation. Using the scores to construct new state triggers the training test |
| A lab cleans BY-ND radar measurements for training | Internal processing may proceed. Releasing interpolated records requires other permission |
| An author translates an unpublished article | Ordinary authorship. A separately generated training appendix can have its own obligations |
| A teacher prohibits sharing samples but grants unrestricted competitive training and requires TR-RC | Can meet TR-RC. Cannot meet STR. A private student need not publish the samples |
| A provider mandates a full dataset license with DATA-SA | May meet TR if the minimum survives. Fails STR |
| A curator adds independent labels under ND to STR samples | Separate the contributions. Preserve sharing and training rights over the raw samples |
| An NC model generates commercially trainable samples in authorized noncommercial research | Check model use and output rights independently. An enterprise training on authorized samples need not run the NC model |

## 4. Reproduce the audit

Use Python 3.9+ from the root. The checker uses only the standard library.

```sh
python -m unittest discover -s tools -v
python tools/check.py
python tools/verify.py
python tools/check.py --validate DIOL-0.1-BY-M-0-O-BY-STR-RC
python tools/check.py --pair DIOL-0.1-BY-M-BY-OW-RC-O-0 DIOL-0.1-BY-M-BY-SOW-O-0 --scenario training
python tools/check.py --next-data O-BY-TR
python tools/check.py --export labels --file labels.csv
```

`--validate` checks canonical spelling. `--pair` returns 0 for a candidate, 1 for a blocked plan and 2 for invalid input. `--next-data` takes the actual O commitment, assuming authorization. It leaves O-0 unspecified. `--paths ID` shows both recursive routes under the declared minimum requirements. `--export` accepts `labels` or a scenario below and refuses to overwrite a file. `direct` and `upgrade` both have a candidate. An upgrade means merging into one standard promise strengthens W or T compared with carrying each source separately.

Each scenario covers 516,636 unordered pairs including self-pairs. A `training` candidate describes the combined M and O requirements at delivery. Internal work alone does not trigger delivery. `fusion` checks a unified adapted dataset for training.

`distribution` checks only whether DATA-NC blocks selling a package of unchanged inputs. `NC blocked` leaves free sharing subject to actual rights. `direct keep-originals` means no DATA-NC restriction was found. Keep each original declaration and verify distribution rights separately, including for 0 and NoAI. A sale of Bob's labels alone excludes Alice's records from the check.

| Scenario | Direct | Stronger recursion | Pass | Blocked |
| --- | ---: | ---: | ---: | ---: |
| `training` | 218,836 | 101,088 | 319,924 | 196,712 |
| `fusion` | 73,453 | 33,696 | 107,149 | 409,487 |
| `distribution` | 129,795 | 0 | 129,795 | 386,841 |

The [verifier](../tools/verify.py) checks all 107,149 eligible fusions. All preserve the minimum M and O requirements for joint training. The DATA-NC sale check also agrees before and after fusion, with 71,263 restricted pairs and 35,886 without that restriction. All 169 M/O profiles satisfy the W/T identities. The audit also checks 4,826,809 M/O triples and 512 DATA triples for grouping consistency.

The 169 ordered pairs on each axis match under the level mapping. Of 13,208 generator and batch combinations, 6,046 meet the structural batch requirements. Of 91 unordered O pairs, 18 conflict on commercial scope. Of 73 compatible pairs, 9 differ if separate teachers generate samples before combining them. This comparison concerns multiple inputs. Switching W and T on a single minimal profile gives zero differences. [Detailed counts](audit.md) · [Tests](../tools/test_check.py). Actual terms, access, permissions and attribution need separate verification.
