import streamlit as st
import joblib
import rag_service as rag
import perplexity_evaluator as pe

# Load your trained model
model = joblib.load('model.pkl')

city_names = ['NewYork', 'Boston', 'Phildelphia', 'Pittsburg', 'Buffalo',
    'AtlanticCity', 'Portland', 'Cambridge', 'Hartford', 'Springfield',
    'Syracuse', 'Baltimore', 'York', 'Trenton', 'Warwick',
    'WashingtonDC', 'Providence', 'Harrisburg', 'Newport', 'Stamford',
    'Worcester', 'Atlanta', 'Brimingham', 'Charleston', 'Charlotte',
    'Louisville', 'Memphis', 'Nashville', 'NewOrleans', 'Raleigh',
    'Houston', 'Georgia', 'Oklahoma', 'Orlando', 'Macon', 'Huntsville',
    'Knoxville', 'Florence', 'Miami', 'Tampa', 'PanamaCity',
    'Kingsport', 'Marshall', 'Mandan', 'Waterloo', 'IowaCity',
    'Columbia', 'Indianapolis', 'Cincinnati', 'Bloomington', 'Salina',
    'KanasCity', 'Brookings', 'Minot', 'Chicago', 'Lincoln',
    'FallsCity', 'GrandForks', 'Fargo', 'Cleveland', 'Canton',
    'Columbus', 'Rochester', 'Minneapolis', 'JeffersonCity',
    'Escabana', 'Youngstown', 'SantaRosa', 'Eureka', 'SanFrancisco',
    'SanJose', 'LosAngeles', 'Oxnard', 'SanDeigo', 'Oceanside',
    'Carlsbad', 'Montrose', 'Prescott', 'Fresno', 'Reno', 'LasVegas',
    'Tucson', 'SanLuis', 'Denver', 'Kingman', 'Bakersfield',
    'Mexicali', 'SilverCity', 'Pheonix', 'SantaFe', 'Lovelock']
cities = dict(zip(city_names, [55, 5, 63, 64, 8, 1, 65, 9, 29, 79, 81, 3,
    89, 83, 85, 86, 67, 28, 56, 80, 88, 0, 6, 12,
    13, 42, 47, 53, 54, 68, 30, 26, 58, 59, 44, 31,
    38, 24, 49, 82, 61, 37, 46, 45, 87, 33, 17, 32,
    15, 4, 71, 35, 7, 51, 14, 40, 22, 27, 23, 16, 10,
    18, 70, 50, 34, 20, 90, 77, 21, 73, 74, 41, 60,
    72, 57, 11, 52, 66, 25, 69, 39, 84, 75, 19, 36, 
    2, 48, 78, 62, 76, 43]))

job_names = ['Actor', 'Engineer', 'Academician', 'Chef', 'HomeMakers', 'Dancer',
    'Singer', 'DataScientist', 'Police', 'Student', 'Doctor',
    'Manager', 'Photographer', 'Beautician', 'CA', 'Blogger', 'CEO',
    'Labourer', 'Accountant', 'FilmDirector', 'Technician',
    'FashionDesigner', 'Architect', 'HouseKeeper', 'FilmMaker',
    'Buisnessman', 'Politician', 'DefencePersonnels', 'Analyst',
    'Clerks', 'ITProfessional', 'Farmer', 'Journalist', 'Lawyer',
    'GovEmployee']
job_titles = dict(zip(job_names, [2, 16, 0, 10, 22, 12, 32, 13, 30, 33, 15,
    28, 29, 5, 8, 6, 9, 26, 1, 19, 34, 18, 4, 23, 20,
    7, 31, 14, 3, 11, 24, 17, 25, 27, 21]))

disease_names = ['NoDisease', 'Epilepsy', 'EyeDisease', 'Alzheimer', 'Arthritis',
    'HeartDisease', 'Diabetes', 'Cancer', 'High BP', 'Obesity']
diseases = dict(zip(disease_names, [8, 4, 5, 0, 1, 6, 3, 2, 7, 9]))

st.set_page_config(page_title="💊 Health Insurance Claim Estimator 💊", layout="wide")
st.markdown("""
<style>
.stApp {
    background-color: #ffffff;
}
h1 {
    color: #fff; 
    font-size:2.5rem;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    text-align: center;
    margin-bottom: 0.7em;
    letter-spacing:1px;
}
.result {
    background: #fffbe6;
    padding: 1.5em 1em;
    border-radius: 20px;
    font-size: 1.5rem;
    margin: 2em 0;
    color: #256029;
    box-shadow: 0 4px 18px rgba(0,0,0,0.09);
    text-align: center;
    font-weight: 700;
}
.user-summary {
    background: #232b3e;
    color: #fff;
    padding: 1em 1em;
    border-radius: 15px;
    font-size:1.1rem;
    margin-bottom:1.5em;
}
</style>
""", unsafe_allow_html=True)

st.markdown("<h1>💊 Health Insurance Claim Estimator 💊</h1>", unsafe_allow_html=True)

with st.form("insurance_form"):
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🧍 Personal Info")
        age = st.slider("🎂 Age", 18, 64, 30)
        sex = st.radio("🚻 Sex", ["Male", "Female"])
        sex_val = 1 if sex == "Male" else 0

        weight_input = st.number_input("⚖️ Weight (kg)", min_value=34.0, max_value=95.0, value=65.0, format="%.2f")
        weight = round(weight_input, 2)

        bmi_input = st.number_input("🧮 BMI", min_value=16.0, max_value=53.1, value=29.5, format="%.2f")
        bmi = round(bmi_input, 2)

        hereditary = st.selectbox("🧬 Hereditary Disease", disease_names)
        hereditary_val = diseases[hereditary]
        dependents = st.slider("👨‍👧‍👦 No. of Dependents", 0, 5, 1)

    with col2:
        st.subheader("🌍 Lifestyle & Location")
        smoker = st.selectbox("🚬 Smoker", ["No", "Yes"])
        smoker_val = 1 if smoker == "Yes" else 0
        city = st.selectbox("🏙️ City", city_names)
        city_val = cities[city]
        bp = st.slider("🩺 Blood Pressure", 0, 122, 75)
        diabetes = st.selectbox("💉 Diabetes", ["No", "Yes"])
        diabetes_val = 1 if diabetes == "Yes" else 0
        regular_ex = st.selectbox("🏃 Regular Exercise", ["No", "Yes"])
        regular_ex_val = 1 if regular_ex == "Yes" else 0
        job = st.selectbox("💼 Job Title", job_names)
        job_val = job_titles[job]

    submitted = st.form_submit_button("🔮 Estimate Claim")

if submitted:
    # --- Claim Prediction Logic ---
    features = [
        age, sex_val, weight, bmi, hereditary_val,
        dependents, smoker_val, city_val, bp,
        diabetes_val, regular_ex_val, job_val
    ]
    prediction = model.predict([features])[0]
    estimated_claim = round(prediction * 15603.83, 2)

    threshold = 10000
    risk_category = "Low Risk" if estimated_claim < threshold else "High Risk"
    risk_color = "#27ae60" if risk_category == "Low Risk" else "#c0392b"

    st.markdown(f"""
        <div class="result">🎉 Your estimated health insurance claim is: 
        <span style="color:#f39c12">Rs/- {estimated_claim:,}</span>
        </div>
        <div style='text-align:center; font-size:1.8rem; font-weight:bold; margin-top: -1em; color: {risk_color};'>
            ⚠️ Risk Category: {risk_category}
        </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
        <div class="user-summary">
        <b>🎂 Age:</b> {age} &nbsp; 
        <b>🚻 Sex:</b> {sex} &nbsp;
        <b>⚖️ Weight:</b> {weight} kg &nbsp; 
        <b>🧮 BMI:</b> {bmi} <br>
        <b>🧬 Hereditary Disease:</b> {hereditary} &nbsp; 
        <b>👨‍👧‍👦 Dependents:</b> {dependents} &nbsp; 
        <b>🚬 Smoker:</b> {smoker} <br>
        <b>🏙️ City:</b> {city} &nbsp;
        <b>🩺 Blood Pressure:</b> {bp} &nbsp;
        <b>💉 Diabetes:</b> {diabetes} &nbsp;
        <b>🏃 Exercise:</b> {regular_ex} &nbsp;
        <b>💼 Job:</b> {job}
        </div>
    """, unsafe_allow_html=True)

# --- New RAG Query Section with Perplexity ---
st.subheader("🤖 Ask a Question About Your Policy")
query_form = st.form("rag_form")
rag_question = query_form.text_area("Enter your question here:", "is cataract surgery covered and up to what amount?")
rag_submitted = query_form.form_submit_button("Get Answer")

if rag_submitted:
    with st.spinner("Searching for policy details..."):
        rag_answer, rag_sources = rag.run_rag_query(rag_question)

    if rag_answer and rag_sources:
        # Calculate perplexity if the answer is successfully generated
        perplexity_score = pe.calculate_perplexity(rag_answer)

        st.info(f"**Question:** {rag_question}")
        st.success(f"**Answer:** {rag_answer}")
        
        # Display the perplexity score
        if isinstance(perplexity_score, (int, float)):
            st.markdown(f"**Perplexity Score:** `{perplexity_score}` (A lower score indicates higher fluency and coherence).")
        else:
            st.warning(f"Perplexity could not be calculated: {perplexity_score}")

        with st.expander("Show Sources"):
            for i, chunk in enumerate(rag_sources, 1):
                st.markdown(f"**{i}. ({chunk['id']})** {chunk['text']}")
    else:
        st.warning("Could not retrieve policy information at this time. Please check your configuration and try again.")
