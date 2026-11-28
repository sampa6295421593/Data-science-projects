# Fast Food Dataset
# 1. Restaurant with the highest number of food items
import pandas as pd
df = pd.read_csv("fastfood.csv")
print(df['restaurant'].value_counts().head(1))
# 2. Top 10 food items with the highest calories
print(df[['restaurant', 'item', 'calories']]
 .sort_values('calories', ascending=False)
 .head(10))
# 3. Average calorie count for each restaurant
print(df.groupby('restaurant')['calories']
 .mean().round(2))
# 4. Restaurant with the highest average protein
print(df.groupby('restaurant')['protein']
 .mean()
 .sort_values(ascending=False)
 .round(2))
# 5. Restaurant with highest and lowest average total fat
print(df.groupby('restaurant')['total_fat']
 .mean()
 .sort_values(ascending=False)
 .round(2))
# 6. Food item with the highest sugar
print(df.loc[df['sugar'].idxmax(),
 ['restaurant', 'item', 'sugar', 'calories']])
# 7. Compare Salad vs Other
print(df['salad'].value_counts())
print(df.groupby('salad')[['calories',
 'total_fat',
 'total_carb',
 'protein']].mean())
# 8. Best combination of low calories and high protein
r = df.groupby('restaurant')[['calories', 'protein']].mean()
r['score'] = (
 (1 - (r['calories']-r['calories'].min()) /
 (r['calories'].max()-r['calories'].min())) +
 ((r['protein']-r['protein'].min()) /
 (r['protein'].max()-r['protein'].min()))
) / 2
print(r.sort_values('score', ascending=False).round(2))
# 9. 10 least healthy items using Health Risk Score
from sklearn.preprocessing import MinMaxScaler
cols = ['calories', 'total_fat', 'sat_fat',
 'trans_fat', 'cholesterol', 'sodium']
x = MinMaxScaler().fit_transform(df[cols])
df['risk_score'] = x.mean(axis=1) * 100
print(df.nlargest(10, 'risk_score')
 [['restaurant', 'item', 'risk_score']]
 .round(2))
# 10. Overall nutritional scoring of restaurants
cols = ['calories','total_fat','sugar','sodium',
 'fiber','protein','vit_a','vit_c']
for c in cols:
 df[c] = df[c].fillna(df[c].median())
 df[c] = (df[c]-df[c].min()) / (df[c].max()-df[c].min())
df['health_score'] = (
 .20*(1-df.calories) +
 .15*(1-df.total_fat) +
 .15*(1-df.sugar) +
 .15*(1-df.sodium) +
 .10*df.fiber +
 .15*df.protein +
 .05*df.vit_a +
 .05*df.vit_c
) * 100
print(df.groupby('restaurant')['health_score']
 .mean().sort_values(ascending=False).round(2))