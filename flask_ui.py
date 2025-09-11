from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

# Load your trained model
model = joblib.load('model.pkl')

# Full city names list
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

# City name to encoded index mapping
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

@app.route('/', methods=['GET', 'POST'])
def insurance_form():
    if request.method == 'POST':
        # Parse form data
        age = int(request.form['age'])
        sex = request.form['sex']
        sex_val = 1 if sex == 'Male' else 0

        weight = round(float(request.form['weight']), 2)
        bmi = round(float(request.form['bmi']), 2)

        hereditary = request.form['hereditary']
        hereditary_val = diseases[hereditary]

        dependents = int(request.form['dependents'])

        smoker = request.form['smoker']
        smoker_val = 0 if smoker == 'Yes' else 1

        city = request.form['city']
        city_val = cities[city]

        bp = int(request.form['bp'])

        diabetes = request.form['diabetes']
        diabetes_val = 1 if diabetes == 'Yes' else 0

        regular_ex = request.form['regular_ex']
        regular_ex_val = 1 if regular_ex == 'Yes' else 0

        job = request.form['job']
        job_val = job_titles[job]

        # Prepare features and predict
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

        return render_template('form.html',
                               city_names=city_names,
                               job_names=job_names,
                               disease_names=disease_names,
                               result=True,
                               estimated_claim=estimated_claim,
                               risk_category=risk_category,
                               risk_color=risk_color,
                               age=age,
                               sex=sex,
                               weight=weight,
                               bmi=bmi,
                               hereditary=hereditary,
                               dependents=dependents,
                               smoker=smoker,
                               city=city,
                               bp=bp,
                               diabetes=diabetes,
                               regular_ex=regular_ex,
                               job=job)
    else:
        return render_template('form.html',
                               city_names=city_names,
                               job_names=job_names,
                               disease_names=disease_names,
                               result=False)

if __name__ == '__main__':
    app.run(debug=True)
