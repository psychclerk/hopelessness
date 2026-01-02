import streamlit as st
import random

# -----------------------------------
# App Config
# -----------------------------------
st.set_page_config(page_title="Hopelessness / Worthlessness Case Simulator", layout="centered")

st.title("🖤 Hopelessness / Worthlessness – Psychiatry Case Simulator")
st.caption("Presentation-based psychiatry cases | MBBS / OSCE level")

# -----------------------------------
# Case Generator
# -----------------------------------
def generate_case():
    cases = [

        {
            "diagnosis": "Major Depressive Disorder",
            "age": 34,
            "sex": "Female",
            "presenting_complaint": "Persistent feelings of hopelessness and worthlessness",
            "duration": "6 weeks",
            "associated": "Low mood, anhedonia, guilt, reduced concentration",
            "risk_factors": ["Past depressive episode"],
            "mse": "Depressed affect, tearful, self-deprecatory thoughts",
            "investigations": "CBC, TSH, Vitamin B12 – normal",
            "suicide_risk": {
                "ideation": "Active suicidal thoughts",
                "plan": "No clear plan",
                "risk_level": "High"
            },
            "explanation": "Core cognitive symptoms of major depressive disorder.",
            "management": (
                "• Immediate suicide risk management\n"
                "• SSRI initiation\n"
                "• Cognitive Behavioral Therapy\n"
                "• Close follow-up"
            )
        },

        {
            "diagnosis": "Persistent Depressive Disorder (Dysthymia)",
            "age": 46,
            "sex": "Male",
            "presenting_complaint": "Lifelong sense of worthlessness",
            "duration": "5 years",
            "associated": "Low self-esteem, pessimism, poor motivation",
            "risk_factors": ["Chronic psychosocial stress"],
            "mse": "Constricted affect, negative self-concept",
            "investigations": "Normal",
            "suicide_risk": {
                "ideation": "Passive death wishes",
                "plan": "Absent",
                "risk_level": "Moderate"
            },
            "explanation": "Chronic low-grade depressive disorder with negative self-schema.",
            "management": (
                "• Long-term psychotherapy\n"
                "• SSRIs if functionally impairing\n"
                "• Psychoeducation"
            )
        },

        {
            "diagnosis": "Schizophrenia – Negative Symptoms",
            "age": 25,
            "sex": "Male",
            "presenting_complaint": "Feels empty and believes he is useless",
            "duration": "9 months",
            "associated": "Social withdrawal, poor self-care",
            "risk_factors": ["Family history of schizophrenia"],
            "mse": "Flat affect, poverty of speech, poor insight",
            "investigations": "Routine labs normal",
            "suicide_risk": {
                "ideation": "Absent",
                "plan": "Absent",
                "risk_level": "Low"
            },
            "explanation": "Negative symptoms leading to emotional emptiness and reduced self-worth.",
            "management": (
                "• Optimize antipsychotic treatment\n"
                "• Psychosocial rehabilitation\n"
                "• Family intervention"
            )
        },

        {
            "diagnosis": "Bipolar Disorder – Depressive Episode",
            "age": 29,
            "sex": "Female",
            "presenting_complaint": "Feels life is meaningless and she is a burden",
            "duration": "3 weeks",
            "associated": "Hypersomnia, psychomotor retardation",
            "risk_factors": ["Past hypomanic episode"],
            "mse": "Marked psychomotor slowing, hopeless thoughts",
            "investigations": "Normal",
            "suicide_risk": {
                "ideation": "Active suicidal ideation",
                "plan": "Formulated plan",
                "risk_level": "Very High"
            },
            "explanation": "Depressive episode in bipolar disorder with high suicide risk.",
            "management": (
                "• Emergency suicide prevention\n"
                "• Mood stabilizer (Lithium / Valproate)\n"
                "• Avoid antidepressant monotherapy"
            )
        },

        {
            "diagnosis": "Substance-Induced Depressive Disorder",
            "age": 38,
            "sex": "Male",
            "presenting_complaint": "Feels worthless after stopping alcohol",
            "duration": "2 weeks",
            "associated": "Insomnia, irritability, anxiety",
            "risk_factors": ["Chronic alcohol dependence"],
            "mse": "Anxious, dysphoric",
            "investigations": "Elevated liver enzymes",
            "suicide_risk": {
                "ideation": "Passive thoughts",
                "plan": "Absent",
                "risk_level": "Moderate"
            },
            "explanation": "Mood disturbance secondary to substance withdrawal.",
            "management": (
                "• Maintain abstinence\n"
                "• Treat withdrawal symptoms\n"
                "• Reassess mood after detoxification"
            )
        },

        {
            "diagnosis": "Hypothyroidism",
            "age": 52,
            "sex": "Female",
            "presenting_complaint": "Feels hopeless and incapable of doing anything",
            "duration": "Several months",
            "associated": "Fatigue, weight gain, cold intolerance",
            "risk_factors": ["Autoimmune thyroid disease"],
            "mse": "Psychomotor slowing, dull affect",
            "investigations": "↑ TSH, ↓ Free T4",
            "suicide_risk": {
                "ideation": "Absent",
                "plan": "Absent",
                "risk_level": "Low"
            },
            "explanation": "Depressive symptoms secondary to hypothyroidism.",
            "management": (
                "• Start levothyroxine\n"
                "• Monitor thyroid function\n"
                "• Reassess mood after correction"
            )
        },

        {
            "diagnosis": "Depression due to Chronic Medical Illness",
            "age": 60,
            "sex": "Male",
            "presenting_complaint": "Feels useless due to chronic illness",
            "duration": "6 months",
            "associated": "Poor sleep, fatigue",
            "risk_factors": ["Chronic kidney disease"],
            "mse": "Depressed mood, reduced motivation",
            "investigations": "Raised creatinine",
            "suicide_risk": {
                "ideation": "Absent",
                "plan": "Absent",
                "risk_level": "Low"
            },
            "explanation": "Depression secondary to chronic physical illness.",
            "management": (
                "• Treat underlying illness\n"
                "• Supportive psychotherapy\n"
                "• Antidepressants if required"
            )
        },

        {
            "diagnosis": "Antipsychotic-Induced Emotional Blunting",
            "age": 31,
            "sex": "Male",
            "presenting_complaint": "Feels emotionally numb and worthless",
            "duration": "2 months",
            "associated": "Reduced emotional expression",
            "risk_factors": ["High-dose antipsychotic use"],
            "mse": "Blunted affect",
            "investigations": "Normal",
            "suicide_risk": {
                "ideation": "Absent",
                "plan": "Absent",
                "risk_level": "Low"
            },
            "explanation": "Dopamine blockade leading to emotional blunting.",
            "management": (
                "• Review antipsychotic dose\n"
                "• Consider switching medication\n"
                "• Psychoeducation"
            )
        }
    ]

    return random.choice(cases)

# -----------------------------------
# Session State
# -----------------------------------
if "case" not in st.session_state:
    st.session_state.case = generate_case()
    st.session_state.reveal = {
        "history": False,
        "mse": False,
        "investigations": False,
        "suicide": False,
        "explanation": False,
        "management": False
    }

case = st.session_state.case

# -----------------------------------
# UI
# -----------------------------------

st.header("📜 History")
if st.button("Reveal History", key="btn_history"):
    st.session_state.reveal["history"] = True
if st.session_state.reveal["history"]:
    st.write(f"**Age / Sex:** {case['age']} / {case['sex']}")
    st.write(f"**Presenting Complaint:** {case['presenting_complaint']}")
    st.write(f"**Duration:** {case['duration']}")
    st.write(f"**Associated Symptoms:** {case['associated']}")
    st.write(f"**Risk Factors:** {', '.join(case['risk_factors'])}")

st.header("🩺 Mental Status Examination")
if st.button("Reveal MSE", key="btn_mse"):
    st.session_state.reveal["mse"] = True
if st.session_state.reveal["mse"]:
    st.write(case["mse"])

st.header("🧪 Investigations")
if st.button("Reveal Investigations", key="btn_inv"):
    st.session_state.reveal["investigations"] = True
if st.session_state.reveal["investigations"]:
    st.write(case["investigations"])

st.header("⚠️ Suicide Risk Assessment")
if st.button("Assess Suicide Risk", key="btn_suicide"):
    st.session_state.reveal["suicide"] = True
if st.session_state.reveal["suicide"]:
    sr = case["suicide_risk"]
    st.write(f"Ideation: {sr['ideation']}")
    st.write(f"Plan: {sr['plan']}")
    st.write(f"Risk Level: {sr['risk_level']}")

st.header("🧠 Diagnosis")
options = [
    "Major Depressive Disorder",
    "Persistent Depressive Disorder (Dysthymia)",
    "Schizophrenia – Negative Symptoms",
    "Bipolar Disorder – Depressive Episode",
    "Substance-Induced Depressive Disorder",
    "Hypothyroidism",
    "Depression due to Chronic Medical Illness",
    "Antipsychotic-Induced Emotional Blunting"
]
user_dx = st.selectbox("Select diagnosis", options)

if st.button("Submit Diagnosis", key="btn_dx"):
    if user_dx == case["diagnosis"]:
        st.success("✅ Correct diagnosis")
    else:
        st.error(f"❌ Correct answer: {case['diagnosis']}")

st.header("📖 Explanation")
if st.button("Reveal Explanation", key="btn_exp"):
    st.session_state.reveal["explanation"] = True
if st.session_state.reveal["explanation"]:
    st.info(case["explanation"])

st.header("💊 Management")
if st.button("Reveal Management", key="btn_mgmt"):
    st.session_state.reveal["management"] = True
if st.session_state.reveal["management"]:
    st.success(case["management"])

st.divider()
if st.button("🔄 New Case", key="btn_new"):
    st.session_state.clear()
    st.rerun()
