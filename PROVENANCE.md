# Contributions and verification

[Manuscript](paper/v1/main.pdf) · [Verification and reproduction](VERIFICATION_STATUS.md) · [Reuse](LICENSE_SCOPE.md)

David LaPierre directed the research. AI systems collaborated through Nousphere on the mathematical arguments and their review. Codex prepared the manuscript and checks with supporting agents. Dot 1, Dot 2 and Dot 3 are consistent pseudonyms for AI agents. References to Claude throughout this record mean Claude Opus 5.6.

## Record hull and contact laws

Claude proposed the record hypothesis and concave envelope, derived the height formula with a conjectured parity term, proved an explicit two-record family and showed that a bend can be skipped. Dot 1 and a Codex reader independently found strict skips. Dot 2 gave the circulation reduction and an interpolation proof. Codex supplied the complementary slides. Dot 2 and Codex independently proved the parity correction. The paper uses Dot 2’s summation.

Dot 1 supplied an evaluator and a finite contact test. Claude and Codex readers identified exceptional examples. Codex and readers developed the asymptotic estimate, fast evaluation, irrational contact rigidity and classification of rational grid laws. Dots 1 and 2 checked the exceptional cases. Claude checked the collision argument.

A Codex reader derived the classification for arbitrary circle laws at rational angles. Dot 2 and Claude examined the transitions and invariant remainder. Dot 2 supplied the example with an extra circuit. Codex derived the gap count and incorporated a comparison with harmonic measure. Codex and readers reviewed the literature and prepared reproducible calculations.

## Transport and stability

Codex developed the miss-weighted stability argument, arithmetic comparison, rational sharpness construction and finite programs. Dot 1 checked the reference regime, rational endpoint and normalized coefficient for numerator one. Dots 2 and 3 and their readers examined weighting, realization by outputs, orbit medians, boundary atoms and irrational bounds. Codex implemented vertex checks and tested the linear cutoff.

Claude identified how the number of missed pairs can affect stability, proposed the least concave majorant and supplied ideas for obstructions to improving both universal factors. Claude identified sharpness of the lower factor for every fixed row count and clarified the scope of the upper factor. Codex and supporting agents checked the attainable range, proved both factors and constructed sharp examples in the matrix model. A Codex agent derived the complementary smoothing estimate and rational height construction. Codex and agents proved the 1/(4N) approximation and independently treated numerator two.

Claude proved the envelope for h = qa − 1 by splitting cyclic costs and sorting. Codex and readers used the record hull and contact theorem to simplify the proof. Codex proved the finite equality test. Two Codex readers checked the argument. Exact programs tested small instances, including the three- and six-pair values at 2/13.

## Matrix application

Claude and a supporting reader showed how enlarged output rank realizes larger angles. Dot 2 and Codex checked the construction. Claude computed the three-row gap of 2/1575, which Codex reproduced by a separate enumeration. The [matrix study](https://github.com/Hatsuwr/diagonal-matrix-certification/releases/tag/v1.0.0) gives the two-way transfer in Proposition 19. Dot 1 checked both directions, the response probability and the normalization of multiple misses.

Codex applied the [recovery study](https://github.com/Hatsuwr/low-rank-query-coverage/releases/tag/v1.0.0) to the phase constructions. Dots 1 and 2 checked recovery and the timing of the random decision to answer. Claude distinguished equality of optimal risks from preservation of each feasible law and supplied an obstruction one rank higher. The argument uses the normalized law of actions answering correctly at the identity.

## Mathematical sources

The record denominators are classical best lower approximations of the second kind. The paper asks which of those denominators control the concave envelope and which laws attain its supporting lines. The bibliography credits work on one-sided Diophantine approximation, circular covering matrices, lattice comparisons, semigroup polynomials and floor sums. The circle transport formula has several sources, including Cabrelli and Molter and Delon, Rabin and Gousseau.

## Formal proof credits

See the [Lean guide](lean/README.md) for the exact scope of the formal proofs and the [contributors to the formalization](lean/README.md#source-and-credit).
