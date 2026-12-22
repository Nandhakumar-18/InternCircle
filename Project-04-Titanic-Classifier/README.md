# Titanic survival classifier

InternCircle · Data Science & AI · Project 04

Can a decision tree predict survival from a passenger's ticket class, recorded sex, age and fare? The model correctly classified **139 of 179** test records. The majority baseline classified 110 correctly.

Read the [short results and limitations](Results.md) or open the [executed Jupyter notebook](Titanic_Classifier.ipynb) to follow the experiment.

![Test predictions and feature importance](results/model_performance.png)

## Experiment

- **Data.** The [local CSV](data/titanic.csv) comes from the [Seaborn Titanic dataset](https://github.com/mwaskom/seaborn-data/blob/master/titanic.csv). All 891 rows are retained. The target is `survived`, with 1 for survival and 0 for death.
- **Preparation.** The input columns are `pclass`, `sex`, `age` and `fare`. Sex is encoded as male = 0 and female = 1. Only age has missing input values. A pipeline fills them with the median learned from training rows.
- **Evaluation.** The stratified 80/20 split and decision tree use seed 42. A training-set majority classifier supplies the baseline. Depth 4 was fixed before the test results were examined.
- **Overfitting.** The difference between training and test accuracy grows at larger depths. The sweep below is an illustration. Use training-only cross-validation for future model selection.

![Training and test accuracy at depths 1 through 12](results/depth_comparison.png)

## Run the notebook

Extract the ZIP, then open PowerShell in the extracted folder. These commands use Python 3.12, the version used to test this project.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyterlab Titanic_Classifier.ipynb
```

Select **Kernel → Restart Kernel and Run All Cells**. With the included dataset and dependencies installed, all cells run offline. If you upload just the notebook to Google Colab, it reads the public CSV online. Library versions can affect the fitted tree, so use the supplied [requirements](requirements.txt) to reproduce the local setup.

## Check the results

The notebook regenerates the write-up and both charts, along with five supporting tables.

| File | Contents |
| --- | --- |
| [Metrics](results/metrics.csv) | Correct count, accuracy, precision, recall, F1 and binary-label mean squared error |
| [Confusion matrix](results/confusion_matrix.csv) | Counts by actual and predicted outcome |
| [Test predictions](results/test_predictions.csv) | Actual and predicted labels for both models. Source row 0 is the first passenger after the header. |
| [Feature importance](results/feature_importance.csv) | Each input's share of impurity reduction |
| [Depth comparison](results/accuracy_by_depth.csv) | Train and test accuracy as fractions and the gap in percentage points |
