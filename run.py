import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from xgboost import XGBRegressor
from sklearn.cluster import KMeans
from sklearn.metrics import mean_absolute_error

ROOT = Path(__file__).resolve().parent
(ROOT/'assets').mkdir(exist_ok=True)
(ROOT/'data').mkdir(exist_ok=True)
rng = np.random.default_rng(42)
n=400
df=pd.DataFrame({'temperature':rng.uniform(40,95,n),'event':rng.integers(0,2,n),'foot_traffic':rng.integers(50,500,n),'x':rng.uniform(0,10,n),'y':rng.uniform(0,10,n)})
df['sales']=25+df.foot_traffic*.5+df.event*45-abs(df.temperature-72)*1.5+rng.normal(0,12,n)
features=['temperature','event','foot_traffic']
model=XGBRegressor(n_estimators=80,max_depth=3,random_state=42,n_jobs=1).fit(df.iloc[:320][features],df.iloc[:320].sales)
out=df.iloc[320:].copy()
out['prediction']=model.predict(out[features])
out['cluster']=KMeans(n_clusters=3,random_state=42,n_init=10).fit(df.iloc[:320][['x','y']]).predict(out[['x','y']])
out.to_csv(ROOT/'data/results.csv',index=False)
ax=out.plot.scatter(x='sales',y='prediction',c='cluster',colormap='viridis')
ax.set_title(f'Synthetic holdout | MAE {mean_absolute_error(out.sales,out.prediction):.1f}')
plt.tight_layout()
plt.savefig(ROOT/'assets/dashboard-preview.png',dpi=160,bbox_inches='tight')
plt.close()
print(out.to_string(index=False))
