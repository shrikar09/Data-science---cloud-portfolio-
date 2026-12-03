# Containerised health service

A Python HTTP service that demonstrates the difference between process
liveness and readiness to receive traffic. The container runs as a
non-root user and checks liveness locally.

```sh
docker build -t service-health .
docker run --rm -p 127.0.0.1:8080:8080 service-health
curl -i http://localhost:8080/live
curl -i http://localhost:8080/ready
```

Use `python health.py` to run without Docker. Both endpoints return HTTP 200
during normal operation. Unknown routes return HTTP 404. Readiness is an
in-memory example. A real deployment can check its dependencies there.

## Traffic and readiness case study

[Open the notebook](traffic-readiness.ipynb) to analyse public Wikimedia pageviews and choose load-test scenarios for the health service. Run all cells in Jupyter or open the notebook from GitHub in Google Colab. For a local Python 3 environment install `jupyterlab` and `matplotlib>=3.6,<4`. The Python cells and charts were executed in a fresh process. Jupyter kernel and Colab execution were not verified.
