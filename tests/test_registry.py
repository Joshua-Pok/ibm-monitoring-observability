import unittest
from src.registry import Registry


class TestRegistry(unittest.TestCase):

    def setUp(self): # setup runs automatically before each test
        self.registry = Registry()

    def test_update_adds_new_metric(self):

        self.registry.update(name="cpu_usage", value = 60)

        expected = {
            "cpu_usage": 60
        }

        self.assertEqual(self.registry.snapshot(), expected)

    def test_update_overwrites_existing(self):
        
        self.registry.update("cpu_usage", 65)

        self.assertEqual(self.registry["cpu_usage"], 65)



    def test_registry_stores_metric_objects(self):
        # instantiate counter
        # register counter
        # assert get_metric returns the exact counter object

