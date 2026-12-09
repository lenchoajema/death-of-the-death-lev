import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Set random seed for full reproducibility
np.random.seed(42)

# ==============================================================================
# 1. SIMULATION CONFIGURATION & BASELINE PARAMETERS
# ==============================================================================
N_SIMULATIONS = 10_000       # Number of Monte Carlo trajectories
START_YEAR = 2026
HORIZON_YEARS = 40           # Simulate 40 years out (2026 to 2066)
TARGET_LEV_WINDOW = 15       # Target 15-year window (by 2041)
INITIAL_AGE = 45.0           # Starting cohort chronological age

# Standard Human Gompertz-Makeham Baseline Parameters (Actuarial Averages)
# h_base(x) = A + R0 * exp(alpha * x)
A_MAKEHAM = 0.0005           # Extrinsic age-independent mortality (accidents, etc.)
R0_GOMPERTZ = 0.00003        # Initial adult mortality rate parameter
ALPHA_AGING = 0.085          # Mortality doubling rate (~8.15 years)

# ==============================================================================
# 2. STOCHASTIC PARAMETER DISTRIBUTIONS (MONTE CARLO PRIORS)
# ==============================================================================
# Rejuvenation efficacy growth rate (eta): annual rate at which therapies
# reduce biological age / damage accumulation (log-normal distribution)
eta_samples = np.random.lognormal(mean=np.log(0.09), sigma=0.35, size=N_SIMULATIONS)

# Maximum Rejuvenation Ceiling (R_max): fraction of age-related hazard 
# theoretically reversible by biological interventions (Beta distribution, 0 to 1)
r_max_samples = np.random.beta(a=6.0, b=2.5, size=N_SIMULATIONS)

# Translational lag / inflection year (t_0): years from 2026 until 
# combinatorial therapies reach 50% clinical deployment
t_inflection_samples = np.random.normal(loc=10.0, scale=3.0, size=N_SIMULATIONS)
t_inflection_samples = np.clip(t_inflection_samples, 3.0, 25.0)

# ==============================================================================
# 3. MODIFIED GOMPERTZ-MAKEHAM HAZARD ENGINE
# ==============================================================================
years = np.arange(0, HORIZON_YEARS + 1)
calendar_years = START_YEAR + years

# Matrices to store trajectories: shape (N_SIMULATIONS, HORIZON_YEARS + 1)
hazard_rates = np.zeros((N_SIMULATIONS, len(years)))
survival_curves = np.ones((N_SIMULATIONS, len(years)))
lev_achieved_year = np.full(N_SIMULATIONS, np.nan)

for i in range(N_SIMULATIONS):
    eta = eta_samples[i]
    r_max = r_max_samples[i]
    t_0 = t_inflection_samples[i]
    
    # Logistic adoption/efficacy curve of rejuvenation therapies over time t
    # Approaches R_max as t increases past inflection point t_0
    rejuvenation_factor = r_max / (1.0 + np.exp(-eta * 4.0 * (years - t_0)))
    
    # Effective biological age progression dampened by cumulative rejuvenation
    chronological_age = INITIAL_AGE + years
    # Baseline Gompertz hazard
    gompertz_hazard = R0_GOMPERTZ * np.exp(ALPHA_AGING * chronological_age)
    
    # Modified Gompertz-Makeham hazard: extrinsic A + attenuated intrinsic hazard
    h_t = A_MAKEHAM + gompertz_hazard * (1.0 - rejuvenation_factor)
    hazard_rates[i, :] = h_t
    
    # Discrete annual survival probability: S(t) = S(t-1) * exp(-h(t))
    for t in range(1, len(years)):
        survival_curves[i, t] = survival_curves[i, t - 1] * np.exp(-h_t[t])
        
    # Check when Longevity Escape Velocity (dh/dt <= 0) is achieved
    dh_dt = np.diff(h_t)
    lev_indices = np.where(dh_dt <= 0)[0]
    if len(lev_indices) > 0:
        lev_achieved_year[i] = START_YEAR + years[lev_indices[0]]

# ==============================================================================
# 4. SUMMARY STATISTICS & BOTTLENECK SENSITIVITY
# ==============================================================================
lev_by_target = np.sum(lev_achieved_year <= (START_YEAR + TARGET_LEV_WINDOW))
prob_lev_15yr = (lev_by_target / N_SIMULATIONS) * 100
median_lev_year = np.nanmedian(lev_achieved_year)
ever_achieved_pct = (np.sum(~np.isnan(lev_achieved_year)) / N_SIMULATIONS) * 100

print("=== MONTE CARLO LEV SIMULATION RESULTS ===")
print(f"Total Trajectories Simulated : {N_SIMULATIONS:,}")
print(f"Cohort Starting Age (2026)   : {INITIAL_AGE} years")
print(f"P(LEV achieved by 2041)      : {prob_lev_15yr:.2f}%")
print(f"P(LEV achieved by 2066)      : {ever_achieved_pct:.2f}%")
print(f"Median Year of LEV Onset     : {median_lev_year:.1f}")

# Export summary dataframe for manuscript tables
results_df = pd.DataFrame({
    "eta_rate": eta_samples,
    "R_max": r_max_samples,
    "t_inflection": t_inflection_samples,
    "LEV_year": lev_achieved_year,
    "Survival_at_40yr": survival_curves[:, -1]
})
results_df.to_csv("lev_simulation_results.csv", index=False)

# ==============================================================================
# 5. PUBLICATION-READY VISUALIZATION
# ==============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.2), dpi=300)

# Panel A: Annual Mortality Hazard Fan Chart (Median + 50% & 90% CI)
p5, p25, p50, p75, p95 = np.percentile(hazard_rates, [5, 25, 50, 75, 95], axis=0)
unmodified_hazard = A_MAKEHAM + R0_GOMPERTZ * np.exp(ALPHA_AGING * (INITIAL_AGE + years))

ax1.plot(calendar_years, unmodified_hazard, "k--", lw=1.5, label="Baseline Gompertz-Makeham")
ax1.plot(calendar_years, p50, color="#1f77b4", lw=2.2, label="Median Modified Hazard")
ax1.fill_between(calendar_years, p25, p75, color="#1f77b4", alpha=0.3, label="50% Credible Interval")
ax1.fill_between(calendar_years, p5, p95, color="#1f77b4", alpha=0.12, label="90% Credible Interval")
ax1.axvline(START_YEAR + TARGET_LEV_WINDOW, color="#d62728", linestyle=":", lw=1.5, label="2041 Target Window")
ax1.set_yscale("log")
ax1.set_title("A. Annual Mortality Hazard Trajectory $h(t)$", fontsize=11, fontweight="bold")
ax1.set_xlabel("Calendar Year")
ax1.set_ylabel("Annual Hazard Rate $h(t)$ (Log Scale)")
ax1.legend(loc="upper left", fontsize=8.5)
ax1.grid(True, which="both", ls="-", alpha=0.2)

# Panel B: Parameter Bottleneck Phase Space (R_max vs eta)
valid_mask = ~np.isnan(lev_achieved_year)
sc = ax2.scatter(
    eta_samples[valid_mask][::5], 
    r_max_samples[valid_mask][::5], 
    c=lev_achieved_year[valid_mask][::5], 
    cmap="viridis_r", alpha=0.65, s=14
)
cbar = plt.colorbar(sc, ax=ax2)
cbar.set_label("Year LEV Achieved ($dh/dt \\leq 0$)")
ax2.axhline(0.75, color="#d62728", linestyle="--", lw=1.2, label="Critical $R_{max}$ Threshold")
ax2.set_title("B. Translational Bottleneck Phase Space", fontsize=11, fontweight="bold")
ax2.set_xlabel("Therapeutic Deployment Rate ($\\eta$)")
ax2.set_ylabel("Max Rejuvenation Ceiling ($R_{max}$)")
ax2.legend(loc="lower right", fontsize=8.5)
ax2.grid(True, alpha=0.25)

plt.tight_layout()
plt.savefig("lev_monte_carlo_preliminary.png", dpi=300)
plt.show()
