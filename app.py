import streamlit as st
import pandas as pd
from pathlib import Path
ROOT=Path(__file__).resolve().parent
st.set_page_config(page_title='Smart Food Truck Sales & Location Prediction',layout='wide')
st.title('Smart Food Truck Sales & Location Prediction')
st.caption('Reconstructed portfolio demo | synthetic data | not original benchmark results')
if not (ROOT/'data/results.csv').exists():
    import subprocess, sys
    with st.spinner('Generating synthetic demonstration data'):
        subprocess.run([sys.executable, str(ROOT/'run.py')], check=True)
df=pd.read_csv(ROOT/'data/results.csv')
a,b,c=st.columns(3)
a.metric('Holdout rows',len(df))
b.metric('Mean absolute error',f"{(df.sales-df.prediction).abs().mean():.2f}")
c.metric('Location clusters',df.cluster.nunique())
st.image(str(ROOT/'assets/dashboard-preview.png'))
df['segment']=df.cluster.astype(str)
st.scatter_chart(df,x='x',y='y',color='segment')
st.dataframe(df,use_container_width=True)
st.download_button('Download results',df.to_csv(index=False),'results.csv')
