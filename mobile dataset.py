# mobile dataset
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
df = pd.read_excel("vnd.openxmlformats-officedocument.spreadsheetml.sheet&rendition=1 (1).xlsx")
# 1
print(df['Brands'].value_counts().head(1))
# 2
print(df[['Brands','Models','Selling Price']]
      .sort_values('Selling Price', ascending=False).head(10))
# 3
print(df.groupby('Brands')['Selling Price'].mean())
# 4
print(df.groupby('Brands')['Discount'].mean().sort_values(ascending=False).head(1))
# 5
print(df.groupby('Brands')[['Rating','Selling Price']]
      .mean().sort_values('Rating', ascending=False).head())
# 6
print(df.groupby('Storage')['Selling Price'].mean())
# 7
df['Discount %'] = df['Discount']/df['Original Price']*100
print(df[['Brands','Models','Discount','Discount %']]
      .sort_values('Discount', ascending=False).head(10))
# 8
x = df.groupby(['Memory','Storage']).agg(
    Price=('Selling Price','mean'),
    Rating=('Rating','mean'),
    Count=('Rating','size')).reset_index()
x = x[x['Count'] >= 5]
x['Balance'] = x['Rating']/x['Price']
print(x.sort_values('Balance', ascending=False).head(10))
# 9
cols = ['Selling Price','Discount %','Memory','Storage','Rating']
a = MinMaxScaler().fit_transform(df[cols].apply(pd.to_numeric, errors='coerce').fillna(0))
df['Value Score'] = ((1-a[:,0])+a[:,1]+a[:,2]+a[:,3]+a[:,4])/5*100
print(df[['Brands','Models','Value Score']]
      .sort_values('Value Score', ascending=False).head(10))
# 10
cols = ['Selling Price','Discount','Memory','Storage','Rating','R']
x = df[cols].apply(pd.to_numeric, errors='coerce')
print(x.corr()['R'].sort_values(ascending=False))