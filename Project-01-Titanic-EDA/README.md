# Who survived the Titanic?

InternCircle · Data Science & AI · Project 01

Open [Titanic_EDA.html](Titanic_EDA.html) in any browser for the complete analysis. The chart, tables and Python code are embedded. Expand any Python cell to read it. [Findings.txt](Findings.txt) contains the three numerical answers in plain text.

## Run the notebook

Use Python 3.10 or later. From this folder in Windows PowerShell, run the following commands. Replace `py` with `python` if that is how you typically run Python.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyterlab Titanic_EDA.ipynb
```

In JupyterLab, select **Kernel → Restart Kernel and Run All Cells**. The notebook checks that cleaning retains 891 rows, preserves the survival outcome, fills all missing values and accounts for every passenger and survivor in each comparison.

Alternatively, upload [Titanic_EDA.ipynb](Titanic_EDA.ipynb) to Google Colab and select **Runtime → Run all**. Without the local CSV, the notebook reads the source online.

## Data and interpretation

The included [passenger records](data/titanic.csv) come from the [Seaborn example data repository](https://github.com/mwaskom/seaborn-data/blob/master/titanic.csv). The notebook uses pandas to read the CSV directly.

Each survival rate divides the survivors in a group by all passengers in that group. The analysis checks whether the sex comparison holds within each class and whether the age ranking changes when estimated ages are excluded. Matching records remain in the sample because the source lacks a unique passenger identifier. These are descriptive comparisons.

## Export

The included HTML is a formatted snapshot of the executed notebook. After editing, run all cells again and use JupyterLab's HTML export to create a new copy in the standard notebook layout.
