import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import cross_val_score
import matplotlib.pyplot as plt

df = pd.read_csv("pokemon.csv")
features = ["hp", "attack", "defense", "sp_attack", "sp_defense", "speed"]
X = df[features]
y = df["type1"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=250, random_state=42)
model.fit(X_train, y_train)
pred = model.predict(X_test)

print("Accuracy:", round(accuracy_score(y_test, pred), 2))
print("Baseline (always guess the most common type):", round(y_train.value_counts(normalize=True).max(), 2)) 


scores = cross_val_score(RandomForestClassifier(n_estimators=250, random_state=42), X, y, cv=5)
print("CV accuracy per fold:", scores.round(2))
print("Mean CV accuracy:", scores.mean().round(2))

for name, imp in sorted(zip(features, model.feature_importances_), key=lambda t: -t[1]):
    print(name, round(imp, 2))

imp = pd.Series(model.feature_importances_, index=X.columns)
imp.sort_values().plot(kind="barh")
plt.tight_layout()
plt.savefig("feature_importance.png")