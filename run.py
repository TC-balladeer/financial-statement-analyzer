from pathlib import Path
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from analyzer import load,analyze

ROOT=Path(__file__).parent
def main():
    rows=analyze(load(ROOT/"data"/"financials.csv"),load(ROOT/"data"/"detail.csv"))
    with open(ROOT/"results"/"ratios.csv","w",newline="",encoding="utf8") as file:
        writer=csv.DictWriter(file,fieldnames=rows[0].keys()); writer.writeheader(); writer.writerows(rows)
    plt.style.use("seaborn-v0_8-whitegrid")
    fig,ax=plt.subplots(2,2,figsize=(11,8),layout="constrained")
    fig.get_layout_engine().set(rect=(.015,.045,.97,.94))
    colors={"Ryanair":"#174a7e","easyJet":"#df6c26"}
    for issuer,c in colors.items():
        subset=[r for r in rows if r["issuer"]==issuer]
        years=[r["year"] for r in subset]
        for j,k,title in [(ax[0,0],"ebit_margin","Operating profit margin"),(ax[0,1],"equity_ratio","Equity / total assets"),(ax[1,0],"roe","Return on average equity")]:
            j.plot(years,[r[k]*100 if r[k] is not None else float("nan") for r in subset],"-o",label=issuer,color=c,linewidth=2.2)
            j.set_title(title,loc="left",weight="bold")
            j.set_xticks(years); j.set_ylabel("%"); j.axhline(0,color="#777",linewidth=.6)
        recent=subset[-2:]
        ax[1,1].plot([r["year"] for r in recent],[r["gross_debt_ebitda"] for r in recent],"-o",label=issuer,color=c,linewidth=2.2)
    ax[1,1].set_title("Gross debt / EBITDA (incl. leases)",loc="left",weight="bold")
    ax[1,1].set_xticks([2025,2026]); ax[1,1].set_ylabel("x")
    ax[0,0].legend(frameon=False,loc="lower right")
    fig.suptitle("European airline financial statements | FY2022-FY2026",fontsize=16,weight="bold")
    fig.text(.028,.012,"Source: Ryanair and easyJet FY2026 annual reports / final results | March vs September fiscal years; reported currencies.",fontsize=8)
    for ext in ("svg","png"):
        fig.savefig(ROOT/"results"/f"financial_analysis.{ext}",dpi=170,bbox_inches="tight")
    for r in rows:
        if r["year"] in (2025,2026): print(r)

if __name__=="__main__": main()
