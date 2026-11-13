"""Reproducible synthetic Lipid Lens benchmarks, independent SciPy/statsmodels references.
Run: python tests/make_reference.py
Requirements: numpy, pandas, scipy, statsmodels
"""
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.formula.api import ols
from statsmodels.stats.anova import anova_lm
from statsmodels.stats.multitest import multipletests
ROOT=Path(__file__).resolve().parent
rng=np.random.default_rng(20261112)
rows=[]
for dose in ['0Gy','2Gy','6Gy']:
 for infection in ['NoInf','Inf']:
  for replicate in range(1,7):
   d={'sample_id':f'{dose}_{infection}_{replicate:02d}', 'radiation':dose,'infection':infection, 'replicate':replicate}
   base=rng.normal(0,0.13)
   d['null']=2**(10+base)
   d['infection_effect']=2**(10+(0.9 if infection=='Inf' else 0)+base+rng.normal(0,.08))
   d['radiation_effect']=2**(10+({'0Gy':0,'2Gy':.6,'6Gy':1.2}[dose])+base+rng.normal(0,.08))
   d['interaction_effect']=2**(10+(1.5 if (dose=='6Gy' and infection=='Inf') else 0)+base+rng.normal(0,.08))
   d['heteroscedastic']=2**(10+(0.15 if infection=='Inf' else 0)+rng.normal(0,.55 if infection=='Inf' else .08))
   rows.append(d)
df=pd.DataFrame(rows)
df.to_csv(ROOT/'factorial_synthetic.csv',index=False)
records=[]
for feature in ['null','infection_effect','radiation_effect','interaction_effect','heteroscedastic']:
 work=df[['radiation','infection',feature]].copy();work['y']=np.log2(work[feature]);
 # Type II sums of squares agrees with common additive-adjusted main-effect conventions;
 # for unbalanced designs this convention must be declared explicitly.
 lm=ols('y ~ C(radiation)*C(infection)',data=work).fit()
 a=anova_lm(lm,typ=2)
 for term,key in [('C(radiation)','radiation'),('C(infection)','infection'),('C(radiation):C(infection)','interaction')]:
  records.append({'feature':feature,'method':'two_way_anova_type_II','term':key,'F':a.loc[term,'F'],'p':a.loc[term,'PR(>F)'],'df1':a.loc[term,'df'],'df2':a.loc['Residual','df']})
 groups=[work.loc[work.radiation==dose,'y'].to_numpy() for dose in ['0Gy','2Gy','6Gy']]
 w=stats.f_oneway(*groups,equal_var=False)
 records.append({'feature':feature,'method':'welch_one_way_radiation','term':'radiation','F':w.statistic,'p':w.pvalue,'df1':2,'df2':np.nan})
 for dose in ['0Gy','2Gy','6Gy']:
  x=work.loc[(work.radiation==dose)&(work.infection=='Inf'),'y'].to_numpy()
  y=work.loc[(work.radiation==dose)&(work.infection=='NoInf'),'y'].to_numpy()
  t=stats.ttest_ind(x,y,equal_var=False)
  records.append({'feature':feature,'method':'welch_pairwise','term':dose+'_Inf_vs_NoInf','F':t.statistic,'p':t.pvalue,'df1':t.df,'df2':np.nan})
ref=pd.DataFrame(records)
for method in ['two_way_anova_type_II','welch_one_way_radiation','welch_pairwise']:
 for term in ref.loc[ref.method==method,'term'].unique():
  idx=ref.index[(ref.method==method)&(ref.term==term)]
  ref.loc[idx,'bh_q']=multipletests(ref.loc[idx,'p'],method='fdr_bh')[1]
ref.to_csv(ROOT/'reference_results.csv',index=False)
print('Wrote',len(df),'synthetic samples and',len(ref),'reference rows')
print('Software versions:', 'numpy',np.__version__, 'pandas',pd.__version__)
