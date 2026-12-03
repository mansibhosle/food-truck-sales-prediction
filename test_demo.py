from pathlib import Path
import unittest
import pandas as pd
class DemoTest(unittest.TestCase):
    def test_results(self):
        root=Path(__file__).resolve().parent
        df=pd.read_csv(root/'data/results.csv')
        self.assertEqual(len(df),80)
        self.assertTrue(df.prediction.notna().all())
        self.assertTrue((root/'assets/dashboard-preview.png').is_file())
if __name__=='__main__': unittest.main()
