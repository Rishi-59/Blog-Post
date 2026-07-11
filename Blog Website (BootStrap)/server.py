from flask import Flask, render_template
import requests
from random import randint

BLOGS_URL = 'https://api.npoint.io/674f5423f73deab1e9a7'


def fetch_posts():
    try:
        response = requests.get(BLOGS_URL, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception:
        # On failure return empty list so templates can still render
        return []


app = Flask(__name__)

@app.route('/')
def index():
    posts = fetch_posts()
    random_post_id = randint(1, len(posts)) if posts else 1
    return render_template('index.html', posts=posts, random_post_id=random_post_id)

@app.route('/about')
def about():
    posts = fetch_posts()
    random_post_id = randint(1, len(posts)) if posts else 1
    return render_template('about.html', random_post_id=random_post_id)

@app.route('/contact')
def contact():
    posts = fetch_posts()
    random_post_id = randint(1, len(posts)) if posts else 1
    return render_template('contact.html', random_post_id=random_post_id)

@app.route('/post/<int:post_id>')
def post(post_id):
    posts = fetch_posts()
    tar_post = None
    for p in posts:
        if p.get('id') == post_id:
            tar_post = p
            break
    random_post_id = randint(1, len(posts)) if posts else 1
    return render_template('post.html', post=tar_post, random_post_id=random_post_id)


if __name__ == '__main__':
    app.run(debug=True)