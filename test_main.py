import unittest
from main import zakat_fitrah
class T(unittest.TestCase):
    def test_fitrah(self): self.assertEqual(zakat_fitrah(4,15000),(10.0,150000))
if __name__=="__main__": unittest.main()
