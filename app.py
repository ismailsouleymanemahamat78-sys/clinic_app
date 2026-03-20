from flask import Flask, render_template, request, redirect
from models import Patient, ClinicQueue

app = Flask(__name__)

clinic = ClinicQueue()@app.route('/')
def home():
    patients = clinic.get_queue()
    total = clinic.total_served()
    return render_template('index.html', patients=patients, total=total)@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        complaint = request.form['complaint']
        patient = Patient(name, age, complaint)
        clinic.add_patient(patient)

        return redirect('/')

    return render_template('register.html')@app.route('/serve')
def serve():
    clinic.serve_patient()
    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)