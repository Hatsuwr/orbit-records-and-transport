# Finite checks for orbit records and circle transport

Use Python 3.12 or later. All eleven programs run with the standard library, without network access. From this folder run

    python -I -B -S run.py

[Recorded output](results.txt) gives a reference run. Keep assertions enabled. The checks below use exact arithmetic. Counts overlap, and some programs use the same routines. No finite search proves the general theorems.

## Start at the first exceptional angle

At 7/15 of a turn, the finite-row optimum can attain the concave envelope at some deficits and miss it at others. Compare the predictions with direct optimization.

- [examples.py](examples.py) checks the interval union and gap count of Corollary 16 at 330 parameter choices. It tests the two three-row cases in Section 10 and all 84 offsets for the eleven-atom example at 2/7.
- [gap.py](gap.py) scans the 32,768 binary masks on fifteen sites. It keeps 1,365 rows including zero, then optimizes over two pure rows and one possible mixture. At deficit 1/10 the maximum is 23/225. At deficit 1/7 it is 62/525, exactly 2/1575 below the envelope. The calculation uses the vertex reduction in Section 3.

## Check the general constructions

| Command after python -I -B -S | What it checks |
|---|---|
| [check.py](check.py) | Compares the height formula, floor sums and direct costs on 28,027 positive records through denominator 160. Checks 121,870 simple cycles through denominator 24, thirty exceptional pairs and the skipped bend at 227/1374. Uses records/skip.py. |
| [records/skip.py](records/skip.py) | Computes the positive records in two ways and tests 2,427 finite row counts. Larger cases illustrate the asymptotic for a run of skipped records. |
| [vertices/strict.py](vertices/strict.py) 100 | Checks heights, symmetry and strict loss for 135,941 designated suffix moves. Also checks auxiliary estimates for the strict loss. |
| [vertices/exception_check.py](vertices/exception_check.py) 99 | Tests exceptional height formulas, support inequalities and compatibility of rotations through odd denominator 99. |
| [transfers.py](transfers.py) | Independently checks arithmetic through denominator 149. Tests one-mesh translations, exceptional mixtures, initial-segment transfers and additional circuits for the passage from a grid to the circle. |

The full arguments and exact hypotheses are in [the manuscript](https://github.com/Hatsuwr/orbit-records-and-transport/releases/tag/v1.0.0). The [matrix certification companion](https://github.com/Hatsuwr/diagonal-matrix-certification/releases/tag/v1.0.0) gives the risk model behind the three-row application.

## [phase-stability.py](phase-stability.py)

For Theorem 17 and Corollary 19 the weighted circle grids check transport by a median, the centered sums, modular inverse witnesses and the arithmetic comparison. The last 15 controls enumerate vertices for small instances of Proposition 18 using exact fractions. They include angles outside the equal-rank matrix model, to test the circle argument separately. For three rows and fraction 2/5 the sharp value grows linearly through excess 1/15, then falls below the linear extrapolation at 2/15.

## [phase-endpoints.py](phase-endpoints.py)

Check the two equality conditions of Corollary 19 on small grid rows, reconstruct feasible rows with one positive slack, and test the loss of nonnegativity beyond the linear range.

## [phase-factors.py](phase-factors.py)

For Theorem 17, check all 26,403 rational height constructions through denominator 64. At 1,298 strict denominator records, also test the complementary rotation and smoothing estimates. This arithmetic check does not prove the general measure inequalities or sharpness.

## [phase-rows.py](phase-rows.py)

In Section 9 check the cyclic distance identity through denominator 95 and the cut calculations through 15. Verify two-cell contacts through odd order 19. Compute the exact values 287/2197 and 294/2197 for three and six possible missed pairs at arc fraction 2/13. The 2/5 computations concern the circle game. This angle is also available with one extra output rank. At equal ranks the matrix arc fraction is below 1/6.
