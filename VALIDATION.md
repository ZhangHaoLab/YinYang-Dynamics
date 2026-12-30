# Local validation for V12

Source archive: YinYang-V12-Research.zip from the V12 submission package. The research directory preserves its original manifest and file layout.

Python 3.12.16, Linux, package versions in requirements.txt. The local figures run completed using the installed environment.

| Check | Observed |
| --- | --- |
| Original manifest | 98 entries matched |
| Standard library regression suite | 3 passed |
| Independent paired calculations | Signs confirmed for 24 of 24 |
| Largest absolute allocation fraction discrepancy | 1.41 × 10⁻¹³ or less |
| Largest absolute crossing discrepancy, bisection vs interpolation | 2.30 × 10⁻⁹ or less |
| Exported figures | All 11 matched the submission PDFs pixel for pixel when rendered with pdftoppm at 72 dpi |

The rendering check is local to the submission bundle. PDF metadata and fonts can vary. Long trajectories can differ across platforms. The historical OpenMP cohorts, extended mode, Windows instructions and remote GitHub Actions were not run during packaging. The legacy figs.py emits a pandas GroupBy.apply deprecation warning. Retain the recorded pandas version for consistent behavior.
