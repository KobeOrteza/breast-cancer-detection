"""Classify tumours as benign or malignant. Educational only, not for medical use."""
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split

data = load_breast_cancer()
Xtr, Xte, ytr, yte = train_test_split(
    data.data, data.target, test_size=0.25, stratify=data.target, random_state=42)
model = RandomForestClassifier(n_estimators=200, random_state=0).fit(Xtr, ytr)
pred = model.predict(Xte)
print(confusion_matrix(yte, pred))
print(classification_report(yte, pred, target_names=data.target_names))
top = sorted(zip(model.feature_importances_, data.feature_names), reverse=True)[:5]
print("Most important features:", ", ".join(str(n) for _, n in top))
