# Titanic survival explorer

[Open the live app](https://interncircle-titanic-nandhakumar.streamlit.app/)  |  [View the prediction screenshot](screenshots/prediction.png)

InternCircle · Data Science & AI · Project 05

This Streamlit app uses the [Project 4 decision tree](../Project-04-Titanic-Classifier) to explore survival estimates for historical passenger profiles.

![Example prediction for a second-class passenger](screenshots/prediction.png)

## Try a prediction

Choose a ticket class and recorded sex, adjust age and fare, then select **Predict survival**. Reset restores the example. Changing an input hides the previous estimate until the new one is calculated.

For a 30-year-old female passenger in second class with a £26 fare, 48 of 53 training passengers who followed the same tree rules survived. The app displays **90.6%**. Changing only the recorded sex to male gives **10.0%**. These percentages describe historical groups and do not establish cause or determine any individual's fate.

[View the mobile layout](screenshots/mobile.png)

## Run locally

Use Python 3.12. From this project folder in Windows PowerShell, run the following commands.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

The saved pipeline is included. To recreate it and run the tests, use the same environment.

```powershell
.\.venv\Scripts\python.exe train.py
.\.venv\Scripts\python.exe -m unittest -v
```

Restart the server after rebuilding the model so Streamlit refreshes the cached copy. Load only trusted joblib files.

## Model and limits

- The [Seaborn Titanic data](https://github.com/mwaskom/seaborn-data/blob/master/titanic.csv) contains 891 passenger records. The training script uses the same stratified split, seed 42, and maximum depth of four as Project 4.
- The order of the input columns is `pclass`, `sex`, `age`, `fare`. The two sex labels in the source are encoded as female = 1 and male = 0. The pipeline learned a median age of 28.5 from the 712 training records.
- The tree classified 139 of 179 test passengers correctly (77.7%). It missed 35 of 69 survivors. The saved model reproduces all 179 Project 4 test predictions.
- Estimates use the observed survival fraction at each leaf. Some groups are small. This is an educational example. The app requests no names or contact details and writes no passenger inputs to disk.

## Streamlit Community Cloud

Use repository `Nandhakumar-18/InternCircle`, branch `main`, entry point `Project-05-Titanic-Streamlit/app.py` and Python 3.12. The pinned dependencies live beside the entry point. The application resolves its model, illustration and stylesheet relative to that file. No API keys are required.
