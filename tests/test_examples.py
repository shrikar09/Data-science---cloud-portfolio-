import importlib.util
import json
from pathlib import Path
import threading
import unittest
from fractions import Fraction
from http.server import ThreadingHTTPServer
from urllib.error import HTTPError
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
def load(name, relative):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

health = load("health", "service-health/health.py")
slo = load("slo", "incident-slo/slo.py")
forecast = load("forecast", "ticket-demand/forecast.py")

class ReliabilityTests(unittest.TestCase):
    def test_probe_http_statuses(self):
        with ThreadingHTTPServer(("127.0.0.1", 0), health.Handler) as server:
            server.ready = True
            runner = threading.Thread(target=server.serve_forever, daemon=True)
            runner.start()
            root = f"http://127.0.0.1:{server.server_port}"
            try:
                for path, body in [("/live", {"alive": True}), ("/ready", {"ready": True})]:
                    with urlopen(root + path, timeout=3) as response:
                        self.assertEqual(response.status, 200)
                        self.assertEqual(json.load(response), body)
                server.ready = False
                with self.assertRaises(HTTPError) as ex:
                    urlopen(root + "/ready", timeout=3)
                self.assertEqual(ex.exception.code, 503)
                with self.assertRaises(HTTPError) as ex:
                    urlopen(root + "/unknown", timeout=3)
                self.assertEqual(ex.exception.code, 404)
            finally:
                server.shutdown()
                runner.join(timeout=3)

    def test_request_weighted_budget(self):
        report = slo.summarise([{"requests": 100, "failures": 5},
                                {"requests": 900, "failures": 0}], Fraction("0.99"))
        self.assertEqual(report["availability"], Fraction(995, 1000))
        self.assertEqual(report["budget_used"], Fraction(1, 2))

    def test_invalid_slo_inputs(self):
        for rows in ([], [{"requests": 3, "failures": 4}]):
            with self.assertRaises(ValueError):
                slo.summarise(rows, Fraction("0.999"))

    def test_weekly_baseline_and_no_future_inputs(self):
        sales = [100 + i % 7 for i in range(60)]
        self.assertEqual(forecast.evaluate(sales, holdout=14), (0, 0))
        with self.assertRaises(ValueError):
            forecast.evaluate(sales[:20])

if __name__ == "__main__":
    unittest.main()
