from flask import Flask, request, jsonify , render_template
from datetime import datetime
import requests
import datetime as dt

url = 'https://dummyjson.com/quotes/1'


def get_quote(url):

    response = requests.get(url)
    data = response.json()
    return data


def get_days_lef():

    today = dt.date.today()
    end_of_year = dt.date(today.year , 12, 31)
    days_left = end_of_year - today

    return days_left


app = Flask(__name__)

current_time = datetime.now()
converted_time = current_time.strftime("%d-%m-%Y")
day = current_time.strftime("%A")

@app.route('/')
def home():
    data = get_quote(url)
    quote = data["quote"]
    author = data["author"]
    return render_template('index.html', day=day, date=converted_time, quote=quote, author=author)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000,debug=True)