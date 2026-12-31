"""Verify a deployed model and assess labelled holdout/drift without collecting user data."""
import argparse, datetime as dt, hashlib, json, math, time, urllib.request
from pathlib import Path
import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score

p=argparse.ArgumentParser()
p.add_argument("--url",default="https://digit-inference-lab.vercel.app/model.json")
p.add_argument("--expected",default=str(Path(__file__).resolve().parent/"public/model.json"))
p.add_argument("--out",default="monitor-result.json")
a=p.parse_args()
expected=json.loads(Path(a.expected).read_text())
start=time.perf_counter()
with urllib.request.urlopen(urllib.request.Request(a.url,headers={"User-Agent":"DigitLab synthetic model monitor/1.0"}),timeout=20) as r:
    raw=r.read(1_000_000);status=r.status
elapsed=(time.perf_counter()-start)*1000
m=json.loads(raw)
weights={k:m[k] for k in ("classes","coefficients","intercepts")}
version="digits-"+hashlib.sha256(json.dumps(weights,sort_keys=True,separators=(",",":"),allow_nan=False).encode()).hexdigest()[:12]
X,y=load_digits(return_X_y=True)
_,test=train_test_split(np.arange(len(y)),test_size=.25,random_state=m["split_seed"],stratify=y)
coef=np.asarray(m["coefficients"]);inter=np.asarray(m["intercepts"])
pred=np.asarray(m["classes"])[np.argmax(X[test]@coef.T+inter,axis=1)]
times=[]
for x in X[test]:
    s=time.perf_counter_ns(); np.argmax(coef@x+inter); times.append((time.perf_counter_ns()-s)/1e6)
times.sort()
a_score=float(accuracy_score(y[test],pred)); f=float(f1_score(y[test],pred,average="macro"))
delta=abs(float(X[test].mean())-m["training_pixel_mean"])
dataset_sha=hashlib.sha256(X.astype("<f8").tobytes()+y.astype("<i8").tobytes()).hexdigest()
ok=(status==200 and version==m["version"]==expected["version"] and raw==Path(a.expected).read_bytes() and dataset_sha==m["dataset_sha256"]==expected["dataset_sha256"] and a_score>=.93 and f>=.93 and delta<1)
out={"observed_at_utc":dt.datetime.now(dt.timezone.utc).isoformat(),"url":a.url,"status":status,"artifact_version":version,"artifact_sha256":hashlib.sha256(raw).hexdigest(),"download_ms":round(elapsed,2),"holdout_accuracy":a_score,"holdout_macro_f1":f,"holdout_rows":len(test),"mean_pixel_shift":delta,"pixel_shift_alert_threshold":1,"local_inference_p95_ms":times[math.ceil(.95*len(times))-1],"passed":ok,"scope":"labelled fixed holdout and downloaded artifact; not live-user drift, production inference latency or an uptime SLA"}
Path(a.out).write_text(json.dumps(out,indent=2)+"\n");print(json.dumps(out,indent=2))
raise SystemExit(0 if ok else 1)
