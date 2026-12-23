# Part C: Ticket Classification Report

Total usable tickets: 673

Training tickets: 538

Testing tickets: 135

Number of categories: 6

## Method

TF-IDF with Logistic Regression.

Duplicate ticket texts were removed before splitting.

## Evaluation

Accuracy: 0.9778

Macro F1: 0.9768

Weighted F1: 0.9778

## Classification Report

```
                       precision    recall  f1-score   support

       app_or_account       0.91      1.00      0.95        20
         food_quality       1.00      1.00      1.00        23
        late_delivery       1.00      0.96      0.98        25
      payment_failure       1.00      0.91      0.95        23
        refund_status       0.95      1.00      0.97        19
wrong_or_missing_item       1.00      1.00      1.00        25

             accuracy                           0.98       135
            macro avg       0.98      0.98      0.98       135
         weighted avg       0.98      0.98      0.98       135

```

## Confusion Matrix

Labels: ['app_or_account', 'food_quality', 'late_delivery', 'payment_failure', 'refund_status', 'wrong_or_missing_item']

```
[[20  0  0  0  0  0]
 [ 0 23  0  0  0  0]
 [ 1  0 24  0  0  0]
 [ 1  0  0 21  1  0]
 [ 0  0  0  0 19  0]
 [ 0  0  0  0  0 25]]
```

## Limitations

The dataset is synthetic. Results do not establish real-world accuracy.
