from flask import Flask, render_template, request, redirect
from models import Patient, ClinicQueue
app = Flask(__name__)

clinic = ClinicQueue()@app.route('/')
def home():
    patients = clinic.get_queue()
    total = clinic.total_served()
    return render_template('index.html', patients=patients, total=total)