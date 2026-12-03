from pathlib import Path
import argparse
import pandas as pd
import numpy as np
from scipy.optimize import linprog
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent
URL='https://raw.githubusercontent.com/SusanCloy/KAG_ConversionAnalysis/main/KAG_conversion_data.csv'
p=argparse.ArgumentParser(); p.add_argument('--published-summary',action='store_true'); args=p.parse_args()
if args.published_summary:
    g=pd.read_csv(ROOT/'published_summary.csv').set_index('xyz_campaign_id')
    provenance='Published campaign totals (Akeredolu, 2025)'
else:
    path=ROOT/'data/KAG_conversion_data.csv'; path.parent.mkdir(exist_ok=True)
    if not path.exists():
        pd.read_csv(URL).to_csv(path,index=False)
    d=pd.read_csv(path)
    cols=['Spent','Impressions','Clicks','Total_Conversion','Approved_Conversion']
    print('Raw shape:',d.shape,'Missing:',d.isna().sum().sum(),'Duplicates:',d.duplicated().sum())
    d=d.drop_duplicates().copy()
    d[cols]=d[cols].apply(pd.to_numeric,errors='raise')
    assert not d[['ad_id','xyz_campaign_id']+cols].isna().any().any()
    assert d.ad_id.is_unique and (d[cols]>=0).all().all()
    assert (d.Approved_Conversion<=d.Total_Conversion).all()
    print('Zero spend rows:',(d.Spent==0).sum())
    d.to_csv(ROOT/'data/cleaned.csv',index=False)
    g=d.groupby('xyz_campaign_id')[cols].sum(); g['ads']=d.groupby('xyz_campaign_id').size()
    provenance='Raw Kaggle dataset mirror'
g['CPA']=g.Spent/g.Approved_Conversion; g['CPC']=g.Spent/g.Clicks; g['efficiency']=1/g.CPA
s=g.Spent.to_numpy(); r=g.efficiency.to_numpy(); B=s.sum(); base=g.Approved_Conversion.sum()
res=linprog(-r,A_eq=[np.ones(len(s))],b_eq=[B],bounds=list(zip(.75*s,1.25*s)),method='highs'); assert res.success
x=res.x; pred=r@x
assert np.isclose(x.sum(),B)
g['optimized_spend']=x; g['projected_conversions']=r*x
out=ROOT/'figures'; out.mkdir(exist_ok=True)
g.to_csv(ROOT/'results.csv'); print(g.to_string()); print('Budget',B,'Baseline',base,'Projected',pred,'Lift %',100*(pred/base-1))
for name, ylabel, title in [('cpa','Spend units per approved conversion','Historical acquisition cost'),('allocation','Spend units','Historical vs optimized budget')]:
    fig,ax=plt.subplots(figsize=(8,4.8)); idx=np.arange(len(g))
    if name=='cpa':
        bars=ax.bar(idx,g.CPA); ax.bar_label(bars,fmt='%.2f',padding=3)
    else:
        ax.bar(idx-.19,s,.38,label='Historical'); ax.bar(idx+.19,x,.38,label='Optimized'); ax.legend()
        ax.set_yscale('log'); ylabel+=' (log scale)'
    ax.set_xticks(idx,[str(i) for i in g.index]); ax.set_xlabel('Campaign ID'); ax.set_ylabel(ylabel); ax.set_title(title); ax.spines[['top','right']].set_visible(False)
    fig.tight_layout(); fig.savefig(out/(name+'.pdf')); fig.savefig(out/(name+'.png'),dpi=160); plt.close(fig)
