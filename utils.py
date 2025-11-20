import pandas as pd

df = pd.read_csv(r'C:\Users\DELL\Desktop\RoadToGreatness\Machine Learning\HeartDiseas\File\heart_disease_uci.csv')
df.head()

df.fillna(method='ffill', inplace=True)

df['fbs'] = df['fbs'].astype(int)

num_cols = ['age', 'trestbps', 'chol', 'thalch', 'oldpeak', 'ca','fbs']
cat_cols = ['sex','cp', 'restecg', 'slope','thal']

import seaborn as sns
import matplotlib.pyplot as plt

sns.barplot(df)

sns.heatmap(df.corr(numeric_only=True), annot=True)