# Quantitative stability on the circle

[Phase](P14D/Phase.lean) checks two upper estimates under explicit comparison hypotheses. For weights wⱼ ≥ 0 with total weight at least one, `P14D.CenteredTests` assumes the integrated per-row comparison at each eligible rational approximation. The derivation of these inequalities from circle measures uses a written proof.

## Theorem 17 and Corollary 19

- For 0 < γ < 1/2 and 0 < δ ≤ 1, `P14D.sharp_upper` bounds the weighted mean by 7/12 times the arithmetic scale. This step assumes the individual miss constraints. The estimate precedes the improvement to the sharp factor 1/2 in the mathematical argument.
- For reduced γ = a/h and δ ≥ 0, `P14D.exact_rational_upper` bounds the mean by ⌊h²/4⌋δ/h. It assumes a weighted deficit of at most δ. This gives the linear upper bound in Corollary 19, including δ = 0.

The lemma `P14D.weight_budget` sums the miss constraints. [Dirichlet](P14D/Dirichlet.lean) proves the rational approximation step. [Center](P14D/Center.lean), [Cells](P14D/Cells.lean) and [Transport](P14D/Transport.lean) handle finite sums and costs.

The sharp factors 1/2 and 1/8, equality ranges, lower constructions, record hull, classification of contact laws, finite stability programs and matrix application rely on written arguments. The arithmetic checks on individual examples are separate from the formal proofs.

## Reproduction

The project contains 7 Lean files including the entry file and supporting modules. [The entry file](Paper14Check.lean) prints the types and axiom reports for 23 named declarations. These include intermediate lemmas. Several declarations can contribute to one manuscript theorem.

The [toolchain](lean-toolchain) pins Lean 4.37.1 (`6be762c4573d467cf3159beda61a8e74cc269a36`). The [manifest](lake-manifest.json) pins Mathlib at `58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf` and records all other dependency revisions. Run the commands from this directory with Lean and Lake available.

    lake exe cache get Paper14Check.lean
    lake build
    lake env lean -s65536 Paper14Check.lean

Compare the final output with [statements.txt](statements.txt), which lists the types followed by their axiom reports. [AXIOMS.txt](AXIOMS.txt) gives a shorter, dependency-only view. The listed declarations depend only on `propext`, `Classical.choice` and `Quot.sound`, or a subset. [SHA256SUMS.txt](SHA256SUMS.txt) lists the distributed files in this directory except the inventory itself.

For a separate kernel replay after the build, use the following command. The prefixes cover the project libraries and the entry module.

    lake env leanchecker -v P14D Paper14Check

## Source and credit

Codex formalized the arithmetic estimates. Dots 1, 2 and 3 and independent readers checked the circle bounds and finite programs. Original Lean code and configuration use the [MIT license](LICENSE-MIT). Dependencies retain their own licenses.
