# Orbit records and transport under a lower bound on arc mass

David LaPierre · December 2026 · v1.0.0 · 32 pages

[Paper](paper/v1/main.pdf) · [LaTeX](paper/v1/main.tex) · [Checks](checks/README.md) · [Lean](lean/README.md) · [Release](https://github.com/Hatsuwr/orbit-records-and-transport/releases/tag/v1.0.0) · [Series](https://github.com/Hatsuwr/approximation-and-recovery)

If every arc of a given length carries enough mass, how far can a probability law on the circle be from the laws invariant under rotation by that length? The envelope and contact results distinguish attainable values from bounds. Section 9 gives quantitative stability, finite programs and rational examples. Section 10 applies these results to matrix certification. The distance concerns phase laws and gives no norm bound on differences between output matrices.

## Reproduce the checks

From the repository root, use Python 3.12 with the [dependencies listed here](checks/README.md).

    python -I -B -S verify.py
    python -B checks/run.py

The first command checks the file inventory. The second runs examples and arithmetic tests with assertions enabled. See the [recorded output](checks/results.txt) and [verification limits](VERIFICATION_STATUS.md).

## Lean verification

Lean verifies the 7/12 upper estimate and the rational linear bound under the stated comparison and budget hypotheses. The sharp constants, contact classification, transport reductions and matrix application have written proofs. See the [statement guide](lean/README.md) and the [printed types and axiom reports](lean/statements.txt). To run the automated proof checks, follow the [rebuild instructions](VERIFICATION_STATUS.md#rebuild-the-proofs).

## Related papers

- [Minimax risk for low-rank matrix certification under a diagonal response requirement](https://github.com/Hatsuwr/diagonal-matrix-certification/releases/tag/v1.0.0)
- [Low-rank recovery with required coverage from column and entry queries](https://github.com/Hatsuwr/low-rank-query-coverage/releases/tag/v1.0.0)

## Citation and credit

Cite the [versioned manuscript](https://github.com/Hatsuwr/orbit-records-and-transport/releases/tag/v1.0.0) using [CITATION.cff](CITATION.cff). See [contributions and AI assistance](PROVENANCE.md) and [licensing](LICENSE_SCOPE.md). The paper is offered under CC BY 4.0. Original code is MIT licensed. Third-party rights are unchanged.
