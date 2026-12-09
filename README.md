# Death of the Death: Modified Gompertz–Makeham LEV Model

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/lenchoajema/death-of-the-death-lev/blob/main/notebooks/lev_monte_carlo.ipynb)

**Author:** Lencho Ajema  
**Discipline:** Computational Systems Biology, AI-Driven Longevity & Neuro-Engineering  
**Target Horizon:** 2026–2041 ($\Delta t^* \le 15\text{ years}$)

---

## Overview
This repository hosts the dynamical modeling code, stochastic Monte Carlo simulations, global sensitivity analyses, and manuscript documentation for *"Death of the Death: Computational Convergence, Longevity Escape Velocity, and the 15-Year Horizon (2026–2041) for Functional Mortality Eradication."*

The framework couples classical human actuarial mortality laws (Gompertz–Makeham) with logistic therapeutic adoption, oncogenic safety ceilings ($R_{\max}$), and information-theoretic neuro-preservation ($\Phi_{\text{BCI}}$) to evaluate the boundary conditions required for Longevity Escape Velocity ($dh/dt \le 0$).

---

## Key Preliminary Findings ($N = 10,000$ Baseline Trajectories)
* **Probability of Achieving LEV by 2041:** `67.48%`
* **Probability of Achieving LEV by 2066:** `68.30%`
* **Median Year of LEV Onset:** `2034.0`
* **Primary Translational Bottleneck:** Maximum biological repair ceiling ($R_{\max} \ge 0.75$) and clinical inflection lag ($t_0$) dominate 2041 mortality hazard variance over raw discovery velocity ($\eta$), as quantified via Partial Rank Correlation Coefficients (PRCC) and First-Order Sobol indices ($S_i$).

---

## Repository Structure

```text
death-of-the-death-lev/
├── README.md                             # Project overview, equations, and Colab launcher
├── requirements.txt                      # Python dependencies (numpy, pandas, matplotlib, scipy)
├── notebooks/
│   └── lev_monte_carlo.ipynb             # Interactive Google Colab notebook (Baseline + Sensitivity)
├── src/
│   └── lev_monte_carlo.py                # Standalone simulation script
├── results/
│   ├── lev_simulation_results.csv        # 10,000 baseline Monte Carlo parameter & survival draws
│   ├── lev_multi_scenario_summary.csv    # Conservative vs. Baseline vs. AI-Accelerated metrics
│   ├── lev_global_sensitivity.csv        # PRCC and First-Order Sobol sensitivity indices
│   ├── lev_monte_carlo_preliminary.png   # Figure 1: Hazard fan chart & bottleneck phase space (300 DPI)
│   └── lev_multi_scenario_sensitivity.png # Figure 2: Multi-scenario curves & sensitivity tornado plot (300 DPI)
└── docs/
    └── manuscript_draft.tex              # LaTeX manuscript source
```
## Reproducing the Simulations
### Option 1: One-Click Cloud Execution (Recommended)
Click the Open in Colab badge at the top of this page and select Runtime → Run all to execute all 30,000 multi-scenario trajectories and download the zipped CSV/PNG bundle.

### Option 2: Local Execution
Bash
git clone [https://github.com/lenchoajema/death-of-the-death-lev.git](https://github.com/lenchoajema/death-of-the-death-lev.git)
cd death-of-the-death-lev
pip install -r requirements.txt
python src/lev_monte_carlo.py
## Citation
### If you reference this model or simulation code, please cite:
```
@misc{ajema2026deathofthedeath,
  author       = {Ajema, Lencho},
  title        = {Death of the Death: Modified Gompertz--Makeham Monte Carlo Model for Longevity Escape Velocity (2026--2041)},
  year         = {2026},
  publisher    = {GitHub},
  journal      = {GitHub repository},
  howpublished = {\url{[https://github.com/lenchoajema/death-of-the-death-lev](https://github.com/lenchoajema/death-of-the-death-lev)}}
}
```
```
<ElicitationsGroup message="To finalize your manuscript and start sharing with professors:">
  <Elicitation label="Write the Discussion, Limitations, and Conclusion sections in LaTeX" query="Write the formal LaTeX Discussion, Limitations, and Conclusion sections for my 'Death of the Death' paper addressing the R_max oncogenic bottleneck, clinical trial latency, and neuro-preservation failsafe."/>
  <Elicitation label="Compile the complete Overleaf LaTeX manuscript into one file" query="Assemble all sections (Title, Abstract, Introduction, Methods, Results, Discussion, Conclusion, and BibTeX references) into a single complete Overleaf LaTeX document."/>
  <Elicitation label="Draft tailored outreach emails to longevity professors" query="Draft 3 tailored cold outreach emails under 150 words to send to Aubrey de Grey (LEV Foundation), Vadim Gladyshev (Harvard), and Michael Levin (Tufts) sharing my preprint and Colab simulation."/>
</ElicitationsGroup>
```
