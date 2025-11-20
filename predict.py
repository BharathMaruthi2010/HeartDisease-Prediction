import pandas as pd

df = pd.read_csv(r'C:\Users\DELL\Desktop\RoadToGreatness\Machine Learning\HeartDiseas\File\heart_disease_uci.csv')
df.head()

df.fillna(method='ffill', inplace=True)

df['fbs'] = df['fbs'].astype(int)

num_cols = ['age', 'trestbps', 'chol', 'thalch', 'oldpeak', 'ca','fbs']
cat_cols = ['sex','cp', 'restecg', 'slope','thal']

from sklearn.preprocessing import LabelEncoder
encode = LabelEncoder()
for col in cat_cols:
    df[col] = encode.fit_transform(df[col])
df[cat_cols] = df[cat_cols].astype(int)

rc = df[cat_cols].merge(df[num_cols], left_index=True, right_index=True)
rc.head()

from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
scaled_data = scaler.fit_transform(rc)
scaled_df = pd.DataFrame(scaled_data, columns=rc.columns)
scaled_df.head()

from sklearn.model_selection import train_test_split
X = scaled_df
y = df['num']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.ensemble import RandomForestClassifier
model = RandomForestClassifier()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)
print("Classification Report:\n", classification_report(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
df['Predicted_Heart_Disease'] = model.predict(scaled_df)
df.head()  