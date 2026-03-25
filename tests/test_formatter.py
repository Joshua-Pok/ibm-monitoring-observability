import unittest
from src.formatter import createMetric

class TestFormatter(unittest.TestCase):
    def test_format_metric_without_labels(self):
        res = createMetric("http_requests_total", description="Total HTTP requests", metric_type="counter", value=1053, labels = {})


        self.assertEqual(res, """# HELP http_requests_total Total HTTP requests
# TYPE http_requests_total counter
http_requests_total 1053""")
