# E-commerce sales and customer concentration

InternCircle · Data Science & AI · Project 03

**Business question**  
Which months and categories generate the most revenue, how dependent is the store on its largest customers, and what should the team test next?

Start with the [one-page management brief](output/pdf/Business_Brief.pdf). The [executed notebook](Sales_Analysis.ipynb) documents the assumptions, methods and checks. The [data note](Data_Note.md) explains how the simulated orders were generated. All figures describe a fictional store in calendar 2025.

![Monthly revenue and month-on-month growth](results/monthly_sales.png)

![Category sales and cumulative spending](results/revenue_mix.png)

## Reproduce the analysis

Extract the ZIP. With Python 3.10 or later installed, run these commands in Windows PowerShell from the extracted folder.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyterlab Sales_Analysis.ipynb
```

In JupyterLab choose **Kernel → Restart Kernel and Run All Cells**. Google Colab can also run the notebook on its own. The first cell regenerates the synthetic orders. Keep any separate dataset outside the output paths. The notebook refreshes the CSV files and PNGs, while the one-page brief is a fixed summary of the supplied 2025 run.

## Supporting files

| File | What it contains |
| --- | --- |
| [Order data](data/orders.csv) | One completed order per row |
| [Monthly trend](results/monthly.csv) | Sales, orders, mean order amount, growth and daily sales |
| [Quarter totals](results/quarterly.csv) | Sales share by quarter |
| [Weekday totals](results/weekday.csv) | Activity adjusted for occurrences of each weekday |
| [Category comparison](results/categories.csv) | Order count, revenue, mean and share |
| [Monthly pivot](results/month_by_category.csv) | Twelve months by four categories |
| [Customer ranking](results/customer_ranking.csv) | Spend, orders, rank and cumulative revenue share |
| [Customer groups](results/segments.csv) | Top 10%, next 10% and remaining 80% |

January's growth is blank because December 2024 is outside the dataset. Tables preserve whole-rupee revenue and round calculated rates to four decimal places.
