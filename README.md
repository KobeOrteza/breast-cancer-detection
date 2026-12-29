# breast-cancer-detection

Classify tumours as benign or malignant. Educational only, not for medical use.

## How it works

A random forest of 200 trees, with a confusion matrix and the five most important features.

## Run

```bash
pip install -r requirements.txt
python main.py
python -m unittest
```

## Example output

```
[[49  4]
 [ 2 88]]
              precision    recall  f1-score   support

   malignant       0.96      0.92      0.94        53
      benign       0.96      0.98      0.97        90

    accuracy                           0.96       143
   macro avg       0.96      0.95      0.95       143
weighted avg       0.96      0.96      0.96       143

Most important features: worst concave points, worst perimeter, worst radius, worst area, mean concave points
```

## Limitations

Educational only. It misses some malignant cases and must not be used for any medical decision.
