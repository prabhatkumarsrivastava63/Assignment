from flask import Flask, render_template, request
from datetime import datetime
import requests

Backend_url = "http://0.0.0.0:9000"

app = Flask(__name__)

@app.route('/')
def home():
    day_of_week = datetime.now().strftime('%A')
    current_time = datetime.now().strftime('%H:%M:%S')
   
    return render_template('index.html', day_of_week=day_of_week, current_time=current_time)

@app.route('/submit', methods=['POST'])
def submit():
    form_data = dict(request.form)
    requests.post(Backend_url + '/submit', json=form_data)
    # Here you would typically send the form_data to the backend server
    return "Form submitted successfully!"

@app.route('/get_data')
def get_data():
    response = requests.get(Backend_url + '/view')
    return response.json()
    
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)

