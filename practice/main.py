from flask import Flask, render_template
from random import randint
from datetime import datetime
import requests

app = Flask(__name__)

@app.route('/')
def index():
    random_number = randint(1, 10)
    current_year = datetime.today().year
    return render_template('index.html', num = random_number, year =current_year)

@app.route('/guess/<string:name>')
def guess(name : str):
    response = requests.get("https://api.agify.io", params={"name": name})
    response_2 = requests.get("https://api.genderize.io", params={"name": name})
    data = response.json()
    data_2 = response_2.json()
    gender = data_2["gender"]
    age = data['age']
    return render_template('guess.html', name = name.title() , gender = gender, age = age)

@app.route('/blog/<number>')
def get_blog(number):
    blogs_url = ' https://api.npoint.io/1d8094710f94e849c041'
    response = requests.get(blogs_url)
    all_posts = response.json()
    return render_template('blog.html', posts = all_posts , number = number)
if __name__ == '__main__':
    app.run(debug=True)