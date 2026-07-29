import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
import pickle

# Load dataset
df = pd.read_csv('waterQuality1.csv')

# Convert all to numeric
df = df.apply(pd.to_numeric, errors='coerce')

# Drop rows where target missing
df = df.dropna(subset=['is_safe'])

# ✅ USE ALL FEATURES (BEST ACCURACY)
X = df.drop('is_safe', axis=1)
y = df['is_safe']

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 🔥 Advanced Pipeline
model = Pipeline([
    ('imputer', SimpleImputer(strategy='mean')),
    ('scaler', StandardScaler()),
    ('rf', RandomForestClassifier(
        n_estimators=500,      # more trees
        max_depth=20,          # deeper trees
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42
    ))
])

# Train
model.fit(X_train, y_train)

# Accuracy
acc = model.score(X_test, y_test)
print("🔥 HIGH Accuracy:", round(acc * 100, 2), "%")

# Save
pickle.dump(model, open('model.pkl', 'wb'))

print("✅ Model Ready")