# Grants, revisions and governance

[Home](../README.md) · [中文](lifecycle.zh-CN.md) · [Specification](spec.md)

**DIOL 0.1 Community Draft · draft-0.1-r4.** These rules describe a proposal. Final grant language and independent legal review remain open. [Section 5](#5-authoritative-language-and-interpretation) governs interpretation of both this document and the specification.

## 1. Scope and continuity

Identify the licensor, the material and revision, the applicable license terms and the permitted activity. Receipt of a copy alone creates no publication duty. Under this proposal, a licensee accepts the terms by exercising rights that depend on this grant. Check independent rights and separate permissions for each use. A licensor may grant only rights they control.

A valid grant cannot be withdrawn unilaterally while its conditions are met. A recipient of an authorized redistribution can rely on the original grant for that version, even after the author changes terms. Mirroring does not transfer authorship. Subsequent revisions require their own authorization.

A verifiably identical copy need not be downloaded again. A documented lossless repack can preserve identity. The same visible text in a revised file does not establish identity. Use the authorized version when uncertain. For a separately identifiable unchanged excerpt, verify coverage and the right to extract it. New chapters receive no old grant by default.

Keep self-contained credit, a version reference and the original terms even if a URL disappears. Dates, digests and mirror references help corroborate identity. A digest alone cannot prove permission. No duty to host the original work or guarantee that a mirror survives.

## 2. Violation and reinstatement

Apply the following rules separately to each licensor. The time periods draw on [GPLv3 section 8](https://opensource.org/license/gpl-3-0). They apply here to DIOL conditions, including BY, M, O and RC.

1. Breach of a condition automatically terminates the affected rights. Stop the violation immediately. A remedy period does not permit continued violations.
2. When the licensee stops all violations, the affected rights are provisionally reinstated unless and until that licensor explicitly and finally terminates the grant.
3. Reinstatement becomes permanent if the licensor does not send notice of the violation by reasonable means within 60 days after all violations cease. For this 60-day period, the date of dispatch controls.
4. A separate remedy applies to the first notice the licensee receives **from that licensor under this license, for any work**. Reinstatement becomes permanent if the licensee cures the violation within 30 days after receiving that notice. The 30-day period runs from receipt. Subsequent notices from that licensor under this license do not qualify for this remedy.
5. Termination leaves licenses already received by downstream parties intact. Until permanent reinstatement, another copy cannot give the violator a fresh grant for the same material.

Correct omitted credit or supply missing materials and fix conflicting terms as applicable. NoAI grants no training permission to reinstate. Remediation for unauthorized training and consequences of past violations require separate review.

## 3. Version authority

Each declaration, including either standalone endpoint, must specify an exact version. DIOL does not imply the current version or permit `latest` or `or-later`. A formally released version is permanently frozen. A licensor may offer another complete authorization. A licensee must choose one valid authorization for each input and comply with all applicable conditions together. Upgrading cannot remove existing SA or RC obligations. Assess different versions separately even when segment names coincide. Maintainers aim to minimize disruption and publish a compatibility analysis without guaranteeing compatibility.

## 4. Community process

Use [the repository](../README.md) for discussion, review and formal releases. The [discussion guide](../CONTRIBUTING.md) describes the current participation policy. During the early RFC, maintainers welcome feedback in issues and do not accept external submissions for inclusion. Maintainers document changes, migration impact and tests. Adoption requires no registration, approval, certification or fee under this proposal. Drafts may change. A formal release requires an explicit decision.

The proposed text policy welcomes copying, translation, modification and independent derivatives. Identify unofficial translations and modifications distinctly, for example `DIOL-modified/ExampleOrg/1.0` or an independent name. Never present modified terms or unofficial versions as official identifiers. Parsers must match whole identifiers and report unknown or external schemes without silently substituting a supported grant.

The naming guidance above describes the proposed DIOL scheme. The [repository licenses](../LICENSE) govern reuse of the current code and documentation. CC BY 4.0 covers the original DIOL draft text and permits translation and adaptation under its terms.

## 5. Authoritative language and interpretation

The English [specification](spec.md) and this English governance document together define the proposed DIOL rules. If a translation differs from either document or leaves a point unclear, the English text of the **same version** prevails. For a draft, compare the same snapshot or commit. A later revision cannot resolve a discrepancy by changing an earlier rule.

The [Simplified Chinese specification](design.md) and [governance translation](lifecycle.zh-CN.md) are project-maintained references. Anyone may report a discrepancy with the two passages and the affected version. If the English text itself is ambiguous, flag it for review.

READMEs, guides, examples, diagrams, compatibility tables in supporting documents, audit results and reference implementations are informative. They cannot create, change or remove obligations. If a tool disagrees with the normative text, follow the text and report the discrepancy. The segment tables in the specification are part of the specification.

This rule governs interpretation of the DIOL proposal only. It does not change the [repository licenses](../LICENSE), [participation policy](../CONTRIBUTING.md) or third-party terms.
