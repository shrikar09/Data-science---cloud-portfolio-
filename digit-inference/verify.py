"""Independent gate: recompute all 450 holdout predictions from deployed JSON weights."""
import hashlib, json, os
from pathlib import Path
import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score
p = Path(os.environ.get("MODEL_OUTPUT", Path(__file__).resolve().parent/"public"))/"model.json"
m = json.loads(p.read_text())
X,y=load_digits(return_X_y=True)
_, te=train_test_split(np.arange(len(y)),test_size=.25,random_state=m["split_seed"],stratify=y)
sha=hashlib.sha256(X.astype("<f8").tobytes()+y.astype("<i8").tobytes()).hexdigest()
assert sha==m["dataset_sha256"]
weights={k:m[k] for k in ("classes","coefficients","intercepts")}
version="digits-"+hashlib.sha256(json.dumps(weights,sort_keys=True,separators=(",",":"),allow_nan=False).encode()).hexdigest()[:12]
assert version==m["version"]
pred=np.asarray(m["classes"])[np.argmax(X[te]@np.asarray(m["coefficients"]).T+np.asarray(m["intercepts"]),axis=1)]
a=float(accuracy_score(y[te],pred)); f=float(f1_score(y[te],pred,average="macro"))
assert abs(a-m["metrics"]["accuracy"])<1e-12 and abs(f-m["metrics"]["macro_f1"])<1e-12
assert a>=.93 and f>=.93
assert all(s["id"] in te and s["label"]==y[s["id"]] and s["pixels"]==X[s["id"]].tolist() for s in m["samples"])
print(json.dumps({"version":version,"holdout_accuracy":a,"holdout_macro_f1":f,"verified_rows":len(te),"verified":True}))
