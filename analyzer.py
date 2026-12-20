"""Financial statement ratios with explicit data validation and missing values."""
import csv
from math import isfinite

def divide(numerator, denominator):
    return numerator/denominator if denominator > 0 else None

def load(path):
    with open(path, newline="",encoding="utf-8-sig") as file:
        return [{k:(v if k in ("issuer","currency") else int(v) if k=="year" else float(v))
                 for k,v in row.items()} for row in csv.DictReader(file)]

def analyze(financials,detail):
    lookup={}
    for d in detail:
        key=(d["issuer"],d["year"])
        if key in lookup: raise ValueError("Duplicate detail")
        if not all(isfinite(v) for k,v in d.items() if k!="issuer"):
            raise ValueError("Nonfinite detail")
        if d["lease_liabilities"] > d["gross_debt_incl_leases"] or any(
            d[k]<0 for k in ("da","fuel","cash_incl_investments","gross_debt_incl_leases","lease_liabilities","cash_ppe")):
            raise ValueError("Invalid debt, lease or expense amount")
        lookup[key]=d
    records=[]
    seen=set()
    previous={}
    for r in sorted(financials,key=lambda x:(x["issuer"],x["year"])):
        key=(r["issuer"],r["year"])
        if key in seen: raise ValueError("Duplicate financial statement")
        seen.add(key)
        if not all(isfinite(v) for k,v in r.items() if k not in ("issuer","currency")):
            raise ValueError("Nonfinite financials")
        if r["revenue"]<=0 or r["assets"]<=0 or r["equity"]>r["assets"]:
            raise ValueError("Invalid financial statement")
        prior=previous.get(r["issuer"])
        if prior and (r["year"]!=prior["year"]+1 or r["currency"]!=prior["currency"]):
            raise ValueError("Nonconsecutive fiscal years or changing currency")
        avg_assets=(r["assets"]+prior["assets"])/2 if prior else None
        avg_equity=(r["equity"]+prior["equity"])/2 if prior else None
        record=dict(issuer=r["issuer"],currency=r["currency"],year=r["year"],
            revenue=r["revenue"],revenue_growth=divide(r["revenue"]-prior["revenue"],prior["revenue"]) if prior else None,
            ebit_margin=divide(r["ebit"],r["revenue"]),net_margin=divide(r["net_income"],r["revenue"]),
            roa=divide(r["net_income"],avg_assets) if prior else None,
            roe=divide(r["net_income"],avg_equity) if prior else None,
            asset_turnover=divide(r["revenue"],avg_assets) if prior else None,
            equity_ratio=divide(r["equity"],r["assets"]),
            liabilities_to_equity=divide(r["assets"]-r["equity"],r["equity"]),
            ebitda=None,ebitda_margin=None,gross_debt_ebitda=None,net_cash=None,
            net_debt_ebitda=None,lease_share=None,fuel_share=None,cfo_margin=None,cash_ppe_margin=None,cfo_less_ppe=None)
        if key in lookup:
            d=lookup[key]
            ebitda=r["ebit"]+d["da"]
            net_cash=d["cash_incl_investments"]-d["gross_debt_incl_leases"]
            record.update(ebitda=ebitda,ebitda_margin=divide(ebitda,r["revenue"]),
                gross_debt_ebitda=divide(d["gross_debt_incl_leases"],ebitda),
                net_cash=net_cash,net_debt_ebitda=divide(-net_cash,ebitda),
                lease_share=divide(d["lease_liabilities"],d["gross_debt_incl_leases"]),
                fuel_share=divide(d["fuel"],r["revenue"]),cfo_margin=divide(d["cfo"],r["revenue"]),
                cash_ppe_margin=divide(d["cash_ppe"],r["revenue"]),cfo_less_ppe=d["cfo"]-d["cash_ppe"])
        records.append(record)
        previous[r["issuer"]]=r
    if not set(lookup)<=seen:
        raise ValueError("Unmatched supplementary statement")
    return records
