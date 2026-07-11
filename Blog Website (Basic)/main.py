from flask import Flask, render_template
import requests

app = Flask(__name__)

@app.route('/')
def home():
    blogs_url = ' https://api.npoint.io/1d8094710f94e849c041'
    response = requests.get(blogs_url)
    all_posts = response.json()
    return render_template("index.html", posts=all_posts)

@app.route('/post/<int:post_id>')
def post(post_id):
    blogs_url = ' https://api.npoint.io/1d8094710f94e849c041'
    response = requests.get(blogs_url)
    all_posts = response.json()
    return render_template("post.html", posts=all_posts, post_id=post_id)
if __name__ == "__main__":
    app.run(debug=True)
