import unittest
from src.counter import Counter
from src.gauge import Gauge


class TestMetrics(unittest.TestCase):
    def setUp(self):
        self.registry = Registry()

    def test_Counter_prevents_negative_increment(self):
        cnter = Counter()

        Counter.increment(-5)


        self.assertRaises(ValueError) # this operation MUST throw


    def test_gauge_allows_decrements(self):
        gauge = Gauge("cpu_usage")

        gauge.increment(10)
        gauge.decrement(5)


        self.assertEqual(gauge.value, 5)


