# Sharp orders for Hardin's two-defect recurrences on five-, six- and seven-row strips with horizontal and antidiagonal bonds

**Authors:** Haobo Ma, Wenlin Zhang

A finite transfer identity gives a written proof of Hardin's empirical recurrence in OEIS A229698 (revision 8, 28 April 2021, Formula) for every width n ≥ 28. This recurrence for three-colourings of five-row strips with two defects is already proved in Lean. We show that its order 21 is minimal and its starting width 28 is sharp. For rows six and seven of A229694 (A229699 and A229700), the minimal orders are 29 and 86, with sharp starting widths 40 and 95. The vectors of continuation counts satisfy recurrences of least orders 31 and 91 starting at widths 42 and 100, respectively. We identify the factors that cancel on passing to the totals.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25852658](https://doi.org/10.5281/zenodo.25852658)
- Concept DOI: [https://doi.org/10.5281/zenodo.25852657](https://doi.org/10.5281/zenodo.25852657)
- License: CC-BY-4.0
- Version: 4
- Mathesis record: [hardin229698](https://mathesis-omega-research.apps.chrono-ai.fun/papers/hardin229698?version=4)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Sharp orders for Hardin's two-defect recurrences on five-, six- and seven-row strips with horizontal and antidiagonal bonds. Mathesis, version 4. https://doi.org/10.5281/zenodo.25852658

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/b49553d10fa7d124749c36dfcd24c77dbe305e47/D5/S3/StatisticalMechanics/Potts/StripDefectsWide/A229698/HardinA229698Strip.lean) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/b49553d10fa7d124749c36dfcd24c77dbe305e47/D5/S3/StatisticalMechanics/Potts/StripDefectsWide/A229698/HardinA229698Strip.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/b49553d10fa7d124749c36dfcd24c77dbe305e47/D5/S3/StatisticalMechanics/Potts/StripDefectsWide/A229698/HardinA229698Strip.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
