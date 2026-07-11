Blog Website (Bootstrap)
=========================

A simple Flask-based blog front-end using the Clean Blog Bootstrap theme and npoint.io as a JSON data source.

Quick start
-----------
1. Create and activate a Python virtualenv.
2. Install requirements: pip install flask requests
3. Run the app: python server.py
4. Open http://127.0.0.1:5000

Notes
-----
- Data: posts are fetched from the remote JSON at https://api.npoint.io/674f5423f73deab1e9a7
- Random Sample Post: server.py now computes a server-side random_post_id and passes it to templates. In templates use: {{ url_for('post', post_id=random_post_id) }} (navbar.html updated).
- Header background: ensure header template receives header_bg as a variable (use {% set header_bg = post.image_url %}, not the quoted string).
- Font Awesome: icons are loaded from the CDN in templates/post.html. To use locally, place Font Awesome assets in /static and load via url_for.

Troubleshooting
---------------
- If icons don't appear, check network access to the CDN or load Font Awesome locally.
- If header image doesn't show, confirm post.image_url exists or provide a fallback static image.

Contact
-------
Repo: Rishi-59/Blog-Post
