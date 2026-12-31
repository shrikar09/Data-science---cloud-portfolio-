# Data science and cloud portfolio

| Project | What it demonstrates |
| --- | --- |
| [DigitLab trained-model inference](digit-inference/) | [Live browser inference](https://digit-inference-lab.vercel.app/), real fitted weights, 97.78% held-out accuracy, MLflow tracking and model verification |
| [Ticket demand forecasting](ticket-demand/) | [Public-data Python notebook](ticket-demand/demand-forecasting.ipynb) with chronological evaluation and a weekly baseline |
| [Containerised health service](service-health/) | Liveness, readiness and [traffic-based load-test planning](service-health/traffic-readiness.ipynb) |
| [Request availability and error budgets](incident-slo/) | [Error-budget scenario notebook](incident-slo/error-budget.ipynb) and request-weighted availability CLI |
| [Medical Procurement ERP](medical-procurement/) | Role-based workflows, stock transactions and container packaging |
| [Retail cancellations and sales exposure](retail-cancellations/) | Monthly cancellation value and sales-adjusted comparisons using public invoice data |
| [Household appliance demand](appliance-demand/) | Hourly electricity profiles and weekday–weekend comparison using metered data |
| [Scanned document block routing](ocr-routing/) | Imbalanced classification, grouped holdout and model error analysis |
| [Airfoil noise estimation](airfoil-noise/) | Regression against a median baseline with wind-tunnel test settings held out |
| [Rain and Seoul bike rental demand](seoul-bike-weather/) | Weather comparisons matched by season, hour and day type |
| [Vinho Verde sensory scores](wine-quality/) | Stratified score comparisons with sample sizes shown |
| [Air-quality telemetry completeness](air-quality-coverage/) | Missing-value handling, monthly coverage and consecutive gaps |

These are self-contained examples. The forecasting notebook uses UCI bike rental data. The original ticket sales script uses synthetic data.


## Automated verification

Run `python -m unittest discover -s tests -v` from the repository root. Tests cover HTTP liveness/readiness behaviour, request-weighted error-budget arithmetic and chronological forecasting with deterministic fixtures. The workflow also builds the service-health container and checks its HTTP endpoints in a temporary GitHub Actions runner. This is a CI smoke deployment, not evidence of a production AWS deployment. [Workflow runs](https://github.com/shrikar09/Data-science---cloud-portfolio-/actions).
