import numpy as np,pandas as pd
from sklearn.ensemble import ExtraTreesRegressor
sets={}
for name,file in zip('ABC',['runs','matched','shift']):
 a=pd.read_csv(file+'.csv').query('end==2400').copy()
 a['scaled']=a.L*a.global_eta
 sets[name]=a
rows=[]
for side in [16,32,64]:
 for src in 'AB':
    a=sets[src];train=a[a.L!=side]
    for seed in [9,10,11,12,13]:
        base=['K','d','E','R']
        estimators=[]
        for features in [base,base+['eta2','eta3','scaled']]:
            m=ExtraTreesRegressor(n_estimators=100,min_samples_leaf=3,random_state=seed).fit(train[features],train.D)
            estimators.append((m,features))
        for dst in 'AB':
            test=sets[dst].query('L==@side')
            err=[np.mean(abs(m.predict(test[fs])-test.D)) for m,fs in estimators]
            rows.append([side,src,dst,seed,*err,err[0]-err[1]])
r=pd.DataFrame(rows,columns=['side','train','test','modelseed','base','eta','gain'])
r.to_csv('replicate.csv',index=False)
print(r.groupby(['side','train','test']).gain.agg(['min','mean','max']).round(6))
for name,u in sets.items():
 print(name,u.groupby('L').apply(lambda g:[round(g[x].corr(g[y]),5) for x,y in [('eta2','E'),('eta2','Q2'),('eta2','C2')] if y in g]).to_list())
