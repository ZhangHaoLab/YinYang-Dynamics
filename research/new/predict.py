"""Independent downstream task on the saved sigma=0.01 replicates.
The same T,U inputs and two noisy outer readings are used for both additions.
Clip U estimates into the closed feasible interval for prediction only.
"""
import numpy as np,pandas as pd
d=pd.read_csv('example_bounded2.csv')
def response(t,u,h,a):
    r=(u+a)/(t+h)
    return abs(2*r/(1+r*r))
# A control given exact signed r, but no per-sample T. Set T to the
# geometric midpoint of the specified interval, a fixed imputation.
s=np.sqrt(.125)
rows=[]
for a in (-.25,.25):
    y=response(d['T'],d.U,1.,a)
    fit=response(d.T_hat,np.clip(d.U_hat,-d.T_hat,d.T_hat),1.,a)
    base=response(s,s*d.U/d['T'],1.,a)
    # Absolute losses are paired by state. The control has extra sign information.
    err=abs(fit-y); ref=abs(base-y)
    rows.append([a,err.mean(),np.quantile(err,.95),ref.mean(),np.quantile(ref,.95),(err<ref).mean()])
pd.DataFrame(rows,columns='a MAE Q95 imputed_MAE imputed_Q95 fraction_lower'.split()).to_csv('prediction.csv',index=False)
print(rows)
