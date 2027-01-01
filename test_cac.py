import importlib.util
from pathlib import Path
import unittest

def load_cac_module():
    cac_path = Path(__file__).resolve().parent / 'cac.file'
    spec = importlib.util.spec_from_file_location('cac', cac_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

cac = load_cac_module()

class TestCalculator(unittest.TestCase):
    def test_add(self):
        self.assertEqual(cac.add(3, 4), 7)
        self.assertEqual(cac.add(-2, 5), 3)

    def test_sub(self):
        self.assertEqual(cac.sub(10, 4), 6)
        self.assertEqual(cac.sub(2, 5), -3)

    def test_mul(self):
        self.assertEqual(cac.mul(6, 7), 42)
        self.assertEqual(cac.mul(5, 0), 0)

    def test_div(self):
        self.assertEqual(cac.div(20, 4), 5.0)
        self.assertEqual(cac.div(7, 0), 'Error: Division by zero')

if __name__ == '__main__':
    unittest.main()
