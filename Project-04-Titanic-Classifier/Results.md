# Titanic survival classifier

**The depth-4 tree made 29 more correct predictions than the baseline, but missed 35 of 69 survivors.**

## Test results

The stratified split put 712 passengers in training and 179 in testing. The majority rule always predicted death. It got 110 test cases right (61.5%). The tree got 139 right (77.7%), a gain of 16.2 percentage points.

| Actual outcome | Predicted death | Predicted survival |
| --- | ---: | ---: |
| Died | 105 correct | 5 false positives |
| Survived | 35 missed survivors | 34 correct |

The tree was right on 34 of 39 survival predictions (87.2% precision). It found only 34 of 69 actual survivors (49.3% recall). This distinction matters if finding survivors is the priority.

## What the tree learned

Recorded sex and ticket class accounted for 59.9% and 20.8% of the tree's impurity reduction. Fare contributed 9.9% and age 9.4%. These values describe how this tree split the historical records. They do not establish causes.

## Limits

From depth 4 to 12, training accuracy rose from 83.1% to 93.8%, while test accuracy moved from 77.7% to 79.9%. The widening gap suggests overfitting. Depth 4 was fixed in advance, and the twelve-depth comparison was exploratory.

Only 179 records were tested. Of these, 43 shared their recorded input values with a training row, and 40 needed the training median age of 28.5 years. Results may vary with the split. This historical exercise cannot establish how the model would perform on a different population.
