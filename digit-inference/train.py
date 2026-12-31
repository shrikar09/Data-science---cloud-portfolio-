"""Train a reproducible classifier and log an actual MLflow run."""
import hashlib, json, os
from pathlib import Path
import numpy as np
import sklearn
import mlflow
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix, log_loss

ROOT = Path(__file__).resolve().parent
OUT = Path(os.environ.get("MODEL_OUTPUT", ROOT / "public"))
OUT.mkdir(parents=True, exist_ok=True)
SEED = 42
dataset = load_digits()
X, y = dataset.data.astype("<f8"), dataset.target.astype("<i8")
ids = np.arange(len(y))
tr, te = train_test_split(ids, test_size=.25, random_state=SEED, stratify=y)
scaler = StandardScaler().fit(X[tr])
clf = LogisticRegression(max_iter=1500, C=1, random_state=SEED).fit(scaler.transform(X[tr]), y[tr])
proba = clf.predict_proba(scaler.transform(X[te]))
pred = clf.classes_[proba.argmax(axis=1)]
baseline = DummyClassifier(strategy="most_frequent").fit(X[tr], y[tr])
metrics = {
    "accuracy": float(accuracy_score(y[te], pred)),
    "macro_f1": float(f1_score(y[te], pred, average="macro")),
    "log_loss": float(log_loss(y[te], proba)),
    "majority_baseline_accuracy": float(baseline.score(X[te], y[te])),
}
# Fold the fitted preprocessing into linear scores so the browser can reproduce predict_proba.
coef = clf.coef_ / scaler.scale_
intercept = clf.intercept_ - coef @ scaler.mean_
weights = {"classes":clf.classes_.tolist(),"coefficients":coef.tolist(),"intercepts":intercept.tolist()}
weight_bytes = json.dumps(weights, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
version = "digits-" + hashlib.sha256(weight_bytes).hexdigest()[:12]
dataset_sha = hashlib.sha256(X.tobytes() + y.tobytes()).hexdigest()
samples = []
for label in clf.classes_:
    # first held-out example for each class, selected by input ordering (not correctness)
    index = next(i for i in te if y[i] == label)
    samples.append({"id":int(index),"label":int(y[index]),"pixels":X[index].astype(int).tolist()})
tracking = os.environ.get("MLFLOW_TRACKING_URI", (ROOT / "mlruns").as_uri())
mlflow.set_tracking_uri(tracking)
mlflow.set_experiment("digit-inference-lab")
with mlflow.start_run(run_name=version) as run:
    mlflow.log_params({"seed":SEED,"test_size":.25,"algorithm":"standard-scaled logistic regression","C":1,"train_rows":len(tr),"test_rows":len(te),"dataset_sha256":dataset_sha,"sklearn_version":sklearn.__version__,"model_version":version})
    mlflow.log_metrics(metrics)
    payload = {"version":version,"dataset":"scikit-learn load_digits / UCI Optical Recognition of Handwritten Digits (8×8 pixels)","dataset_sha256":dataset_sha,"split_seed":SEED,"train_rows":len(tr),"test_rows":len(te),"total_rows":len(y),"metrics":metrics,"confusion_matrix":confusion_matrix(y[te],pred,labels=clf.classes_).tolist(),"scikit_learn":sklearn.__version__,"mlflow_run_id":run.info.run_id,"training_pixel_mean":float(X[tr].mean()),"samples":samples,**weights}
    (OUT / "model.json").write_text(json.dumps(payload, indent=2, allow_nan=False)+"\n")
    # Actual MLflow run stores parameters, metrics and the precise portable model artifact.
    mlflow.log_artifact(str(OUT/"model.json"),artifact_path="models")
    print(json.dumps({"model_version":version,"mlflow_run_id":run.info.run_id,"train_rows":len(tr),"test_rows":len(te),**metrics},indent=2))
    # Gate before publishing; compare with the held-out set, not training accuracy.
    if metrics["accuracy"] < .93 or metrics["macro_f1"] < .93:
        raise SystemExit("Held-out evaluation below release gate")
