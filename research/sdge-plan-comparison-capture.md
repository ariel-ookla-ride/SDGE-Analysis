# SDG&E My Energy Center plan-comparison tool — captured output

Captured: Jul 24, 2026, from My Energy Center → Billing → Pricing Plans.
SDG&E's tool uses the last 12 months of billed usage priced at bundled SDG&E rates
(their disclaimer: CCA generation costs are proxied by SDG&E generation and "do not
reflect the actual CCA costs").

## SDG&E estimate on July 24, 2026

SDG&E named **EV-TOU-5**, the plan in use that day, as "Your Best Plan" at an estimated $4,519.65 per year.
The [rate plan comparison](https://littledog-inds.github.io/SDGE-Analysis/#s3) uses different usage dates.

## Full table ("View All (6)")

| Plan | Est. yearly cost | Est. annual savings vs current |
|---|---|---|
| EV-TOU-5 (current) | $4,519.65 | $0.00 |
| EV-TOU-2 | $5,464.92 | −$945.27 |
| DR-SES (legacy solar TOU) | $6,098.32 | −$1,578.67 |
| TOU-DR1 | $6,373.78 | −$1,854.13 |
| TOU-DR (grandfathered) | $6,491.35 | −$1,971.70 |
| TOU-DR2 | $6,621.44 | −$2,101.79 |

## Comparison with this analysis (SDG&E-bundled scenario)

"Our model" is the `SDGE` (bundled) row of `data/plan_results.csv`, written by
`analysis/analyze_norelief.py`. Δ is the model minus the tool, as a share of the tool.

| Plan | SDG&E tool | Our model | Δ |
|---|---|---|---|
| EV-TOU-5 | $4,519.65 | $4,144.39 | −8.30% |
| EV-TOU-2 | $5,464.92 | $5,178.27 | −5.25% |
| TOU-DR1 | $6,373.78 | $6,196.22 | −2.79% |
| TOU-DR2 | $6,621.44 | $6,492.44 | −1.95% |

Both comparisons rank these four plans in the same order, with EV-TOU-5 first.
The model costs 1.95% to 8.30% less than the tool estimates. The tool used the
last 12 months of billed usage available on July 24, 2026. The model
prices the 365-day interval window (2025-11-26 to 2026-11-25) at 6/1/2026 table rates.
The usage dates differ. The cause of the cost difference remains undetermined.

Their tool omitted TOU-ELEC and TOU-DR-P; it cannot model CEA generation rates, the CEA
relief credit, behavior changes, or batteries.
