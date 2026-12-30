# Multiscale cancellation and state recovery in Yin–Yang oscillators

Computational supplement to the manuscript. Extract both subfolders into the same directory. Use a working copy because the scripts overwrite the corresponding output tables. Python 3.12 and package versions are in versions.txt. For the new experiments only NumPy, pandas and Matplotlib are needed. The original large heterogeneous-rate simulations also require a C++ compiler and OpenMP.

## Check the supplied results

From the directory containing this file run the following commands. The first verifies the supplied file contents without requiring any Python packages. Run it before regenerating tables or figures.

    python verify_files.py
    cd new
    python check.py
    python sign.py
    python predict.py
    python plots.py
    cd ../baseline
    python Check.py
    python Paired.py
    python EulerChecks.py
    python nested.py
    python References.py
    python bridge.py
    python analytic.py
    python independent.py
    cd ..
    python export_figures.py

The check in new/check.py tests the supplied tables, explicitly sums disjoint pairs in six trajectories regenerated with real angles, and enumerates discrete two-site gain cases. The script independent.py regenerates the 24 original pairs, including a bisection calculation. See baseline/rerun.txt and new/verify.log. All figure panels are computed from numerical data or analytic expressions. The PDF export uses the figure-generating programs in baseline and the two PDFs produced by new/plots.py. The generated figures directory is optional.

## Reproduce the additional experiments

From new/ run the following in order.

    python lattice.py 4
    python edges.py
    python noise.py
    python predict.py
    python sign.py
    python check.py
    python plots.py

The argument 4 sets the number of CPU workers. Use 1 for sequential execution. To recompute just the paired summaries from fields.csv run python lattice.py summary. Slight floating-point differences across systems can affect long trajectories. Compare unrounded numerical results with a tolerance. Plot metadata and PDF fonts may vary.

## File guide

| Sections | Inputs and outputs | Interpretation |
|---|---|---|
| 2–4, A4–A6 | baseline/README.txt and the exact arithmetic scripts | Algebra, collisions, partition identities and analytic pattern controls. |
| 5.1–5.4, 6.1–6.5, A1–A4 | baseline/allocation.csv, roots.csv, audit.csv, residual.csv, recalculated.csv | The two original groups each have 12 independent starts. These 24 pairs also enter the gain test. |
| 5.5, 6.6, A9 | new/fields.csv, paired.csv, grid.csv, grid.log | 48 independent starts indexed by lattice side and field, 384 trajectories and 1,920 observations including initialization. Four couplings and all times within a start are repeated conditions. |
| 4.6, 5.6, 6.7, A7 | new/edges.csv, edges_summary.csv, edges.log | All four gain settings share the same phase trajectories. The gain map is shared across neighborhoods. The baseline table is required for a consistency check. |
| 3.11, 5.7, 6.8, A8 | new/states.csv, noise.csv, range.csv, noise.log, example_bounded2.csv, example_direct3.csv | The two example files contain all 20,000 states at noise standard deviation 0.01. The sweep holds the signed ratios fixed while changing the scale. |
| 6.8, A8.1–A8.2 | new/prediction.csv, sign.csv | Prediction uses clipped estimates. The selective direction test uses the original noisy readings and the known error standard deviation. |
| S1–S3 | baseline/runs.csv, matched.csv, shift.csv | Archived cohorts A, B, C. These heterogeneous-rate simulations were retained from the earlier study. They were not rerun during this revision. See baseline/README.txt for regeneration instructions. |

The grid tables use P4 and P8 as percentages, and delta, sd, lo and hi as percentage points. Intervals are pointwise across the 16 initial fields in each condition. Box and cross differences are eight minus four, whereas the cancellation gap is four minus eight. The fields and edges tables use fractions. In the gain analysis, pair + same + mismatch = 1. Subtract ratio_loss from the unit-gain pair fraction to evaluate Eq. (A7). This estimates a ratio of expectations, distinct from averaging random ratios.

In noise.csv, signerr and infeasible are fractions of the stated group among valid inversions. In range.csv, invalid is a count out of 20,000. The last column reports the inadmissible fraction conditional on a positive denominator. In sign.csv, wrong_per_input and wrong_per_decision use different denominators. The near and away groups use the true ratio for retrospective evaluation only.

References.csv maps the main text and supporting information to 37 bibliographic entries. The manuscript describes the role of AI assistance in preparing and checking code, calculations and text.
