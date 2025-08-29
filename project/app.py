import requests
from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def home():
    url='https://api.nasa.gov/planetary/apod'
    params = {'api_key': 'd7t0mrx2JANjKPi5d8iHGU93323dFdiBN17HflrQ'}
    
    # Make a GET request to the NASA APOD API
    data = requests.get(url, params=params).json()
    return render_template('index.html', data=data) # Pass the data to the template

if __name__ == '__main__':
    app.run(debug=True)