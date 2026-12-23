# Refund Risk Prediction Report

Dataset rows: 4000

Training rows: 3200

Testing rows: 800

Target: refund_requested

Selected model: Logistic Regression

Best ROC-AUC: 0.6382

Data are synthetic. Results are not production performance estimates.

Models were compared on the same held-out test set; selection on this set can make the selected score optimistic.

Actual delivery time was excluded because it may not be known at prediction time.

## Logistic Regression

ROC-AUC: 0.6382

Average Precision: 0.1862

Classification Report:

```
              precision    recall  f1-score   support

           0       0.93      0.60      0.73       715
           1       0.15      0.61      0.24        85

    accuracy                           0.60       800
   macro avg       0.54      0.60      0.49       800
weighted avg       0.85      0.60      0.68       800

```

Confusion Matrix:

```
[[427 288]
 [ 33  52]]
```


## Random Forest

ROC-AUC: 0.5992

Average Precision: 0.1442

Classification Report:

```
              precision    recall  f1-score   support

           0       0.89      0.99      0.94       715
           1       0.12      0.01      0.02        85

    accuracy                           0.89       800
   macro avg       0.51      0.50      0.48       800
weighted avg       0.81      0.89      0.84       800

```

Confusion Matrix:

```
[[708   7]
 [ 84   1]]
```
