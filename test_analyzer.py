import unittest
from pathlib import Path
from analyzer import analyze,load,divide

ROOT=Path(__file__).parent
class Tests(unittest.TestCase):
    def setUp(self):
        self.f=load(ROOT/"data"/"financials.csv")
        self.d=load(ROOT/"data"/"detail.csv")
        self.r=analyze(self.f,self.d)
    def row(self,issuer,year):
        return next(r for r in self.r if r["issuer"]==issuer and r["year"]==year)
    def test_observations(self): self.assertEqual(len(self.r),10)
    def test_operating_margin(self): self.assertAlmostEqual(self.row("Ryanair",2026)["ebit_margin"],2374.2/15544.3)
    def test_roe_average(self): self.assertAlmostEqual(self.row("easyJet",2026)["roe"],20/((3498+3957)/2))
    def test_revenue_growth(self): self.assertAlmostEqual(self.row("easyJet",2026)["revenue_growth"],10737/10106-1)
    def test_missing_first_year(self): self.assertIsNone(self.row("easyJet",2022)["roe"])
    def test_missing_detail(self): self.assertIsNone(self.row("Ryanair",2024)["gross_debt_ebitda"])
    def test_lease_inclusive(self): self.assertAlmostEqual(self.row("easyJet",2026)["gross_debt_ebitda"],2841/891)
    def test_net_cash(self): self.assertEqual(self.row("easyJet",2026)["net_cash"],268)
    def test_cash_proxy(self): self.assertEqual(self.row("easyJet",2026)["cfo_less_ppe"],-131)
    def test_zero_denominator(self): self.assertIsNone(divide(10,0))
    def test_duplicate(self):
        with self.assertRaises(ValueError): analyze(self.f+[self.f[0]],self.d)
    def test_invalid_leases(self):
        bad=[dict(x) for x in self.d]; bad[0]["lease_liabilities"]=99999
        with self.assertRaises(ValueError): analyze(self.f,bad)
    def test_unmatched(self):
        bad=[dict(x) for x in self.d]; bad[0]["year"]=2029
        with self.assertRaises(ValueError): analyze(self.f,bad)
if __name__=="__main__": unittest.main()
