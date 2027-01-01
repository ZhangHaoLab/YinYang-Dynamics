# YinYang-Dynamics

**[Preprint · Zenodo · 10.5281/zenodo.25857313](https://doi.org/10.5281/zenodo.25857313)**  
Hao Zhang, Lili Wang, Yujun Qi & Yulan Feng (2027) · *Multiscale cancellation and state recovery in Yin-Yang oscillators*

**Multiscale cancellation and state recovery in Yin–Yang oscillators**  
Software by Hao Zhang · Northwest Minzu University

[中文说明](README.zh-CN.md) · [Experiment index](research/README.md) · [Validation](VALIDATION.md) · [Citation](CITATION.cff)

Four elliptical motions can sum to a circle even when neither intermediate pair does. Which information survives grouping, and what can be recovered from measurements of contrast?

For aligned components with semiaxis amplitudes $a,b$, Euler's formula gives

$$a\cos\theta+i b\sin\theta=\frac{T}{2}e^{i\theta}+\frac{U}{2}e^{-i\theta},\qquad T=a+b,\quad U=a-b.$$

Both quantities add under aligned superposition. The contrast $|U|/T$ for $T>0$ discards scale and the sign of the dominant axis. The experiments measure how that loss affects cancellation and recovery.

![Rotary decomposition of the oscillator](research/baseline/rotary.png)

## Reproduce the figures

Use Python 3.12 from the repository root. No network access is needed after installing dependencies.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python reproduce.py
```

On Windows PowerShell, replace the activation line with `.\.venv\Scripts\Activate.ps1`. Use normal Python execution with assertions enabled. Each numerical run creates its own directory under `runs/`. The final line beginning with `PDFs` gives the output location.

| Command | Scope |
| --- | --- |
| `python reproduce.py verify` | Verify the original 98 manifest entries using only the standard library. |
| `python -m unittest discover -s tests -v` | Test archived sampling, cancellation and decision counts without external packages. |
| `python reproduce.py check` | Recompute sign and prediction summaries, check tables and run baseline controls including 24 independent pair calculations. |
| `python reproduce.py figures` | Default. Run checks and export Figures 1–10 and A1 using supplied data and recomputed summaries. |
| `python reproduce.py extended --workers 4` | Also rerun the additional lattice, edge and noise experiments first. Workers apply to the lattice stage. |

For historical cohorts A–C, follow the [Linux C++/OpenMP instructions](research/baseline/README.txt) in a separate working copy. No mode rebuilds every historical simulation. Direct execution inside research/ may overwrite reference tables.

## Inspect two results

- [Figure 9](research/new/Fig09.png) · [Source table](research/new/edges_summary.csv). Changing gains while holding phase and local contrast fixed lowers the four-neighbor pair fraction from 94.36% to 59.61%. This comparison concerns frozen fields.
- [Figure 10](research/new/Fig10.png) · [Decision counts](research/new/sign.csv). At noise SD 0.01, the rule makes 18,055 decisions in 20,000 cases. Near balance it decides only 183 of 1,046 cases, with eight errors. Report coverage alongside conditional error.

## Citation and reuse

Please cite the software using [CITATION.cff](CITATION.cff) and identify the
commit or release used. Software v1.0.0 accompanies manuscript V13. Cite the paper separately using its DOI.

- **Software**. Original Python and C++ source files, tests, build and automation scripts, and workflow configuration are licensed under the [Apache License 2.0](LICENSE). See [NOTICE](NOTICE) for attribution.
- **Data**. Original simulation outputs and numerical result tables in the two research subdirectories are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [scope and exceptions](DATA_LICENSE.md).
- **Figures and other materials**. Rendered figures, manuscripts and documentation are outside these grants. Third-party materials retain their original terms.
