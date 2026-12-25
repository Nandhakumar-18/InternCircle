"""Streamlit interface for the InternCircle Titanic classifier."""
from base64 import b64encode

import streamlit as st

from predictor import (CLASSES, MODEL_PATH, ROOT, SEX_CODES, estimate,
                       load_pipeline, passenger_frame)

st.set_page_config(page_title="Titanic survival explorer", page_icon="🚢", layout="wide")
st.html(f"<style>{(ROOT / 'style.css').read_text(encoding='utf-8')}</style>")


@st.cache_resource(show_spinner=False)
def load_model():
    return load_pipeline(MODEL_PATH)


def reset_inputs():
    st.session_state.update(ticket="Second", sex="Female", age=30, fare=26,
                            saved=("Second", "Female", 30, 26))


illustration = b64encode((ROOT / "liner.svg").read_bytes()).decode("ascii")
st.html(f"""
<header class="masthead">
  <div class="intro">
    <div class="voyage">NORTH ATLANTIC &nbsp; / &nbsp; APRIL 1912</div>
    <h1>Titanic survival explorer</h1>
    <p>Explore how a decision tree estimates survival from four passenger details.</p>
  </div>
  <img alt="" src="data:image/svg+xml;base64,{illustration}">
</header>
""")

try:
    model = load_model()
except FileNotFoundError:
    st.error("The saved model is missing. Run python train.py in the app folder, then reload this page.")
    st.stop()
except Exception:
    st.error("The classifier could not load. Check the installed versions and rebuild it with python train.py.")
    st.stop()

if "ticket" not in st.session_state:
    reset_inputs()

inputs, result = st.columns([1.06, 1], gap="medium")
with inputs, st.container(border=True, key="controls"):
    st.html('<div class="label">01 &nbsp; / &nbsp; INPUTS</div><h2>Passenger details</h2>')
    a, b = st.columns([1, 1.15], gap="medium")
    with a:
        ticket = st.selectbox("Ticket class", list(CLASSES), key="ticket")
    with b:
        sex = st.radio("Recorded sex", list(SEX_CODES), horizontal=True, key="sex")
    age = st.slider("Age in years", 1, 80, key="age")
    fare = st.slider("Fare paid in pounds", 0, 512, format="£%d", key="fare")
    run, reset = st.columns([2.1, 1])
    with run:
        predict = st.button("Predict survival", type="primary", width="stretch")
    with reset:
        st.button("Reset", on_click=reset_inputs, width="stretch")

current = (ticket, sex, age, fare)
if "saved" not in st.session_state or predict:
    st.session_state.saved = current

with result, st.container(border=True, key="outcome"):
    st.html('<div class="label">02 &nbsp; / &nbsp; MODEL OUTPUT</div><h2>Survival estimate</h2>')
    if st.session_state.saved != current:
        st.info("Your inputs have changed. Select Predict survival to calculate the new estimate.")
    else:
        try:
            row = passenger_frame(*current)
            score = estimate(model, row)
        except ValueError:
            st.warning("Check the ticket class, recorded sex, age and fare, then try again.")
        except Exception:
            st.error("The model could not calculate a prediction. Reset the inputs or reload the app.")
        else:
            chance = score.probability
            st.metric("Estimated survival probability", f"{chance:.1%}", label_visibility="collapsed")
            st.html(f"""
            <div class="meter"><div style="width:{chance * 100:.4f}%"></div></div>
            <div class="scale"><span>0%</span><span>100%</span></div>
            <div class="ticket">{ticket} class &nbsp; &middot; &nbsp; {sex} &nbsp; &middot; &nbsp; Age {age} &nbsp; &middot; &nbsp; £{fare}</div>
            <div class="explanation"><strong>{score.survivors} of {score.count}</strong> training passengers
            who followed the same decision rules survived.</div>
            """)
            st.html('<p class="caution">This estimate describes a historical group. It cannot determine an individual passenger’s fate.</p>')
    with st.expander("How the model works"):
        st.write("The tree asks up to four yes/no questions about recorded sex, ticket class, age and fare. "
                 "The displayed percentage is the share of survivors in the final training group.")
        st.write("The model learned from 712 records in the Seaborn Titanic dataset. It correctly classified "
                 "139 of 179 test passengers (77.7%) but missed 35 of the 69 survivors. Small groups can give extreme estimates.")
        st.write("The historical records have only two sex labels. Missing training ages were filled with the training median of 28.5 years.")
        st.markdown("[View the Project 4 evaluation](https://github.com/Nandhakumar-18/InternCircle/tree/main/Project-04-Titanic-Classifier)")
st.html('<footer class="note">InternCircle &nbsp; / &nbsp; Project 05 <span>Educational simulation using historical Titanic records. No personal details are needed.</span></footer>')
