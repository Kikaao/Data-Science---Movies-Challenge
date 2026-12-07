import numpy as np
import pandas as pd
from semopy import Model, calc_stats

# ==========================================
# 1. Generate synthetic data
# ==========================================

rng = np.random.default_rng(42)

n = 500

# Latent variables
SQ = rng.normal(0, 1, n)

CS = 0.7 * SQ + rng.normal(0, 0.6, n)

CL = (
    0.3 * SQ
    + 0.6 * CS
    + rng.normal(0, 0.5, n)
)


# Generate observed variables
def indicator(latent, loading):
    return loading * latent + rng.normal(0, 0.4, n)


data = pd.DataFrame({
    "SQ1": indicator(SQ, 0.9),
    "SQ2": indicator(SQ, 0.8),
    "SQ3": indicator(SQ, 0.7),

    "CS1": indicator(CS, 0.9),
    "CS2": indicator(CS, 0.8),
    "CS3": indicator(CS, 0.7),

    "CL1": indicator(CL, 0.9),
    "CL2": indicator(CL, 0.8),
    "CL3": indicator(CL, 0.7)
})

print("\nDataset:")
print(data.head())

data.to_csv("customer_data.csv", index=False)


# ==========================================
# 2. Define SEM model
# ==========================================

model_description = """
# Measurement model

SQ =~ SQ1 + SQ2 + SQ3
CS =~ CS1 + CS2 + CS3
CL =~ CL1 + CL2 + CL3

# Structural model

CS ~ SQ
CL ~ SQ + CS
"""


# ==========================================
# 3. Estimate model
# ==========================================

model = Model(model_description)

result = model.fit(data, obj="MLW")

print("\nOptimization result:")
print(result)


# ==========================================
# 4. Parameter estimates
# ==========================================

estimates = model.inspect(std_est=True)

print("\nParameter estimates:")
print(estimates.to_string(index=False))


# ==========================================
# 5. Goodness of fit
# ==========================================

stats = calc_stats(model)

metrics = [
    "DoF",
    "chi2",
    "chi2 p-value",
    "CFI",
    "TLI",
    "GFI",
    "AGFI",
    "NFI",
    "RMSEA",
    "AIC",
    "BIC"
]

print("\nModel fit statistics:")
print(stats[metrics].T)


# ==========================================
# 6. Structural relationships
# ==========================================

structural = estimates[
    (estimates["op"] == "~")
    & (estimates["lval"].isin(["CS", "CL"]))
    & (estimates["rval"].isin(["SQ", "CS"]))
]

print("\nStructural relationships:")
print(structural.to_string(index=False))


# ==========================================
# 7. Direct and indirect effects
# ==========================================

def coefficient(dependent, independent):
    row = estimates[
        (estimates["lval"] == dependent)
        & (estimates["rval"] == independent)
        & (estimates["op"] == "~")
    ]

    return float(row["Est. Std"].iloc[0])


a = coefficient("CS", "SQ")
b = coefficient("CL", "CS")
c = coefficient("CL", "SQ")

indirect = a * b
total = c + indirect

print("\nMediation analysis:")

print(f"Direct effect:   {c:.4f}")
print(f"Indirect effect: {indirect:.4f}")
print(f"Total effect:    {total:.4f}")


# ==========================================
# 8. Export results
# ==========================================

estimates.to_csv("sem_estimates.csv", index=False)
stats.T.to_csv("sem_model_fit.csv")