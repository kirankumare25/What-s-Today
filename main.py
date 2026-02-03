from flask import Flask, request, jsonify , render_template
from datetime import datetime


app = Flask(__name__)


current_time = datetime.now()

converted_time = current_time.strftime("%d-%m-%Y")
day = current_time.strftime("%A")
img_file = f"{day.lower()}.jpg"


@app.route('/')
def home():
    return render_template('index.html', day=day, date=converted_time, image=img_file)



if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000,debug=True)