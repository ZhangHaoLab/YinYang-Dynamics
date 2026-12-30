Baseline calculations. Run from the baseline directory in a working copy.

Run python Check.py on the supplied tables to check the reported means, crossings and block enumeration.
Run python Hierarchy.py to draw Figure 4 and check 576 ordered pairs using exact arithmetic.
Run python Allocation.py to regenerate allocation.csv and the numerical entries in Table 4 from Field.py.
Each row is one frozen field averaged over offsets, block origins and orientations. Fractions have unit sum.
The arrays use the same seeds as Crossing.py. The reduction occurs during summation, not during time evolution.
Main figures 1 through 8 use Unit.py, Rotary.py, ProbesFigure.py, Hierarchy.py, figs.py, Primary.py, Maps.py and Zoom.py.
Supplementary Figure A1 uses Primary.py. Other plots are intermediate diagnostics.

Baseline checks and controls
From the extracted folder run these checks with Python 3.12 and the packages in ../versions.txt:
python Paired.py
python Unit.py
python Rotary.py
python EulerChecks.py
python bridge.py
python nested.py
python References.py
python ProbesFigure.py
python analytic.py
python independent.py
python sensitivity.py

Section A6. Run EulerChecks.py to regenerate rotary_checks.csv. Each row gives one weighted sum, its two rotary coefficients and the cancellation. The separate phase checks run in memory at eight points per row. All 13,824 comparisons use fractions. Run Rotary.py to regenerate rotary.png. The original checks were performed on the supplied tables and independently regenerated main fields. The derivations in the text apply to arbitrary phases.

Section A5 uses bridge.py and nested.py, both of which need only standard Python.
bridge.py checks the balance identity over 14,400 ordered merges.
nested.py verifies the two-stage design over 1,080 reconstructions. In nested_checks.csv
h and k denote the two balanced totals and b,c give the final reference. The e columns
contain exact depths, with fractions in numerator/denominator format. Import as text.
pairs.csv contains the 625 pairs tested for identification of the absolute difference.
The 605 ambiguous rows include two inputs with equal readings and distinct magnitudes.
The other 20 designs meet Theorem 3.
Paired.py checks the orientation of Figure 5 against Table 3, the example in Section 3.10 and the Table 4 differences. It writes paired_effects.csv. The parent folder contains References.csv.
The supplied earlier simulation tables were retained. The main 24 matched fields were
independently regenerated. The large supplementary cohorts A, B and C are archived data.

References.py verifies 198 reconstructions and 625 two-reading ambiguities using exact fractions.
references_test.csv contains reference signals, readouts and reconstructions. two_reading_collisions.csv
contains the 625 distinct state pairs and their shared readings. analytic.py also tests unequal site gain.
independent.py uses real angles, disjoint trees and bisection. It needs allocation.csv and roots.csv.
sensitivity.py needs the resulting recalculated.csv and computes the q control in contrast_control.csv.
difference_pp is in percentage points. The other per-field quantities in that CSV are fractions.
The finite cases illustrate the algebra, without replacing the proofs.

To regenerate the earlier lattice data in a fresh directory with Python, NumPy, pandas, SciPy, matplotlib, scikit-learn and GNU C++ with OpenMP:
python Field.py
g++ -O3 -march=native -ffast-math -fopenmp Test.cpp -o test6
./test6
python analyze.py
python figs.py
Field.py also produces perturbation diagnostics not analyzed in this draft. Test.cpp generates runs.csv (two rows per trajectory). analyze.py generates means.csv, auc.csv and transfer.csv. Plot scripts require a writable folder. Floating-point differences may affect the trajectories. The input files in this archive are copies of the earlier simulation results.

Additional controls: execute in the same directory after the preceding commands.
python Geometry.py
g++ -O3 -march=native -ffast-math -fopenmp Matched.cpp -o matched
./matched
./matched shift
python Validate.py
python Maps.py

runs.csv, matched.csv and shift.csv are cohorts A, B and C. Each includes 816 runs at two endpoints. Only the final endpoint enters the regressions. Matched.cpp stores both the time mean and L squared times the temporal variance (prefix V). Q is the absolute window mean of q. C is the magnitude of the mean phasor. The g suffix denotes global statistics. Fields with the same L and seed within each cohort are paired across both topology and K. Seeds refer to internal field indices and differ between cohorts.
kernel.csv stores the common-frequency comparisons; shapes are given as rows x columns. predictions.csv stores the target D and conditional predictions. estimates.csv gives mean errors and paired 95% bootstrap intervals for each method minus eta. Fold zero trains on all B and tests on C. Other folds hold out the specified side within B. The two ablations remove the L multiplier (raw) or the global term (local).
Install NumPy, SciPy, pandas, matplotlib and scikit-learn. For exact package versions see ../versions.txt. OpenMP compilation targets Linux. All files use comma-separated decimal-point numbers. Rebuild in an empty copy to preserve provided outputs.

Continuous observation weights
Run python Crossing.py after Geometry.py, followed by python Zoom.py. The inputs are 12 initial fields from seed 20261225 and 12 new fields from seed 310109. Each field is shared by both neighborhoods. For each pair, 201 weights are evaluated on fixed final lattices. sweep.csv stores the two mean imbalances and roots.csv the bracketing samples and linear interpolation. Both seed groups also enter the hierarchy analysis. The plots in the manuscript use zoom.png, not the intermediate crossing.png. For a quick redraw, use Zoom.py directly with the supplied tables.

Diagnostic calculations (run after the preceding stages)
python Audit.py
python Residual.py
python Primary.py
python Replicate.py
audit.csv compares phase and amplitude roots and tests angular resolution. residual.csv partitions local discrepancies at the theoretical crossing. replicate.csv crosses training and evaluation cohorts at each held-out size.
Six-site comparison and third harmonic (A3)
python Harmonics.py
harmonics.csv reports the two phase moments and full nonlinear averages for two quadrature grids and six contrast levels. The column clusters gives the number of equally spaced phases. Each phase has equal multiplicity.

After the lattice simulations run Allocation.py and Hierarchy.py, followed by the Baseline checks above and Check.py.
