# -*- coding: utf-8 -*-
"""
Author: Pablo Ojeda Doménech
Start date: 13/05/25
End date: ---

AIRBNB VALENCIA DATA ANALYSIS
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import sweetviz as sv

## data_link = 'https://data.insideairbnb.com/spain/vc/valencia/2025-03-15/data/listings.csv.gz'

# %%
df = pd.read_csv('listings.csv')

# %%

df = df[['id', 'room_type', 'neighbourhood_cleansed', 'latitude', 'longitude', 'accommodates', \
               'bathrooms', 'bedrooms', 'price']] 
    
df.rename(columns={'neighbourhood_cleansed': 'neighbourhood'}, inplace=True)

df['price'] = df['price'].apply( 
    lambda x: float(str(x).replace('$', '').replace(',', '')) if pd.notnull(x) else np.nan
)

df['room_type'] = df['room_type'].apply(
    lambda x: 'Entire apartment' if x == 'Entire home/apt' else x
)

df['id'] = df['id'].astype(str)

df_clean = df.copy()

df_clean.to_csv('listings_clean.csv', index=False)
# %%

df_c = pd.read_csv('listings_clean.csv')

# %%
price_type_viz =sns.boxplot(data=df_c, x='room_type', y='price', log_scale=10, hue='room_type')
plt.show()

# %%
sns.set(rc={"figure.figsize":(20, 10)})

price_accommodates_viz = sns.boxplot(data=df, 
            x='accommodates', 
            y='price', 
            log_scale=10, 
            hue='accommodates',
            legend=False)



plt.show()

# %%

df_c.dropna(subset=['price'], how='any', inplace=True)

report = sv.analyze(
    df_c,
    target_feat='price'
)
# %%

report.show_html(
    filepath='report.html',
    open_browser=False
)