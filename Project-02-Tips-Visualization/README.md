# Restaurant bills and tips

InternCircle · Data Science & AI · Project 02  
Data visualization with Matplotlib and Seaborn

Start with the [four-chart dashboard](charts/tips_dashboard.png). The [service mix chart](charts/service_by_day.png) explains a limitation of the daily comparison. Every weekend observation was a dinner, while nearly every Thursday observation was a lunch.

![Histogram, daily box plots, bill and tip scatter plot, and correlation matrix](charts/tips_dashboard.png)

![Meal counts by day and service](charts/service_by_day.png)

## Project files

- [Executed notebook](Tips_Visualization.ipynb) includes the questions, choices, code, chart outputs and interpretation.
- [Python script](tips_charts.py) reproduces the same figures and captions.
- [Written takeaways](Takeaways.txt) contains a numerical finding for each chart.
- [Original CSV](data/tips.csv) is a local copy of the [Seaborn Tips dataset](https://github.com/mwaskom/seaborn-data/blob/master/tips.csv). It has 244 observations, no missing fields and one repeated row. There is no transaction identifier, so the analysis retains all records.

## Run locally

Extract the ZIP first. In the extracted folder, use Python 3.10 or later. These Windows PowerShell commands create an isolated environment and run the script.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe tips_charts.py
```

Close each plot window to continue if your Python setup opens figures. To run the notebook instead, use the command below and select **Kernel → Restart Kernel and Run All Cells**.

```powershell
.\.venv\Scripts\python.exe -m jupyterlab Tips_Visualization.ipynb
```

The code reads the included CSV offline. In Google Colab you can upload the notebook by itself and run all cells with internet access. Seaborn downloads its copy if the local CSV is absent.

Both entry points write the two 150 dpi PNGs to `charts/` and refresh `Takeaways.txt`. The script and notebook are alternatives. Running either one is sufficient.
