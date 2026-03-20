from flask import Flask, render_template, request, redirect
from models import Patient, ClinicQueue
app = Flask(__name__)

clinic = ClinicQueue()