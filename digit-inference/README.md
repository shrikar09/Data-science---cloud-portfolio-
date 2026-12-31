# DigitLab — trained-model inference and MLOps

A reproducible classification project using the real [scikit-learn digits dataset](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html), sourced from the UCI Optical Recognition of Handwritten Digits dataset. Logistic regression, fitted on 1,347 training rows after a stratified split, predicts the 10 digit classes. The 450 test rows remain separate from training and preprocessing.

**[Live inference demo](https://digit-inference-lab.vercel.app/)** · [Workflow runs](https://github.com/shrikar09/Data-science---cloud-portfolio-/actions)

The app runs the trained model's actual coefficients and intercepts in the browser. The fitted preprocessor has been folded into the weights. No external inference service, hard-coded predictions, user data collection or paid infrastructure is required. The example inputs are actual held-out images; custom drawing is out-of-distribution and is educational only.

## Reproducible results

| Metric | Measured |
| --- | ---: |
| Model version | digits-b95127048b84 |
| Holdout accuracy | 97.78% |
| Macro F1 | 97.76% |
| Majority-class baseline | 10.22% |
| Training / test rows | 1347 / 450 |

See [actual MLflow run result](evidence/training-result.json), model weights and confusion matrix in [model.json](public/model.json). See the data fingerprint and content-addressed model identity in the artifact. These are fixed-test results, not performance on arbitrary real-world handwriting.

## Workflow

```mermaid
flowchart LR
 A["Real digits dataset"] --> B["Stratified train/test split"]
 B --> C["Fit scaling + classifier on train only"]
 C --> D["Evaluate on held-out test rows"]
 D --> E["MLflow metrics + artifact"]
 E --> F["Content-addressed model version"]
 F --> G["Verified browser inference"]
 G --> H["Local latency + score monitoring"]
 F --> I["Scheduled model revalidation + artifact checks"]
```

## Run training and checks

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python train.py
python verify.py
node tests/inference.test.mjs
python -m http.server 8080 --directory public
```

Training logs parameters, accuracy, F1, log loss, baseline and the complete portable artifact to a local MLflow tracking directory. The artifact is identified by a hash of the fitted weights, not by the run identifier. A fresh run receives a different run ID. The default MLflow file tracking store is local; no shared production MLflow server is asserted. The model is versioned in Git, with the full experiment logs uploaded as CI artifacts. CI trains an isolated candidate, evaluates it against explicit gates and does not automatically promote it to production.

## Verified live model evidence

The first [live artifact and holdout probe](evidence/live-monitor.json) on 31 December 2026 returned HTTP 200, matched the deployed model artifact byte-for-byte, and independently reproduced the 97.78% accuracy on all 450 held-out rows. The [training and MLflow CI run](https://github.com/shrikar09/Data-science---cloud-portfolio-/actions/runs/52869100964) succeeded and produced the experiment artifact. The measured download time includes the network/proxy, while inference time was measured locally, not on a production inference server.

## Monitoring

The app counts local predictions, low model scores and measures browser inference latency. No central user telemetry or live-user drift claims are made. Run `python monitor.py` to download the live model, verify its exact content and rerun the 450-row holdout, calculate mean pixel shift against training and measure local inference latency. Its labelled fixed holdout is a regression monitor, not a substitute for fresh labelled user data. MLflow and CI tracking are reproducible on the pinned package versions.

The scheduled workflow produces evidence artifacts and rejects a candidate below 93% accuracy/macro F1. The live deployment is published separately after testing.
