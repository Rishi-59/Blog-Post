# Blog Post Application - Templating with Jinja & Form Automation

A Flask-based blogging application that demonstrates the power of **Jinja2 templating** for rendering dynamic web content and **HTML form processing** with email automation. This project is part of the 100 Days Learning Challenge (Days 57-60) focused on mastering server-side templating, form handling, and backend automation.

## 📋 Overview

This application fetches blog posts from an external API and displays them using Jinja2 templates. It showcases practical templating features and form handling including:

- **Template inheritance** - Efficient HTML structure reuse
- **Dynamic content rendering** - Populating templates with Python data
- **Control structures** - Loops and conditionals in templates
- **Template variables** - Passing data from Flask routes to templates
- **HTML Form Processing** - Handling POST requests and extracting form data
- **Email Automation** - Sending automated emails via SMTP with form submissions

## ✨ Features

- 🏠 **Home Page** - Display all available blog posts in a list view
- 📖 **Individual Post Pages** - View detailed content for each blog post
- 📧 **Contact Form** - HTML form with Bootstrap styling for user submissions
- 🤖 **Email Automation** - Automated email delivery of contact form data via SMTP
- 🎨 **Clean UI** - Static files for styling and assets with Bootstrap framework
- 🔗 **API Integration** - Fetches posts from an external API endpoint
- ✉️ **About & Contact Pages** - Additional pages with form functionality

## 📁 Project Structure

```
.
├── server.py            # Main Flask application with form & email handling
├── requirements.txt     # Python dependencies
├── pyproject.toml       # Project configuration
├── .env                 # Environment variables (email credentials)
├── templates/           # Jinja2 HTML templates
│   ├── index.html      # Home page template (all posts)
│   ├── post.html       # Individual post page template
│   ├── contact.html    # Contact form page
│   ├── about.html      # About page
│   ├── navbar.html     # Navigation bar component
│   ├── header.html     # Page header component
│   └── footer.html     # Footer component
├── static/             # Static files (CSS, JS, images)
│   ├── css/            # Stylesheets
│   ├── js/             # JavaScript files
│   └── assets/         # Images and icons
└── README.md           # This file
```

## 🛠️ Installation

### Prerequisites

- Python 3.12 or higher
- pip or uv package manager
- Gmail account (for email automation)

### Setup Steps

1. **Clone or navigate to the repository:**
   ```bash
   cd "Day 57_59_60 - Templating With Jinja"
   ```

2. **Create and activate a virtual environment (optional but recommended):**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

   Or with uv:
   ```bash
   uv sync
   ```

4. **Set up environment variables:**
   Create a `.env` file in the project root with your Gmail credentials:
   ```
   AUTOMATION_EMAIL=your-email@gmail.com
   PASSWORD=your-app-password
   PERSONAL_EMAIL=your-personal-email@gmail.com
   ```
   
   **Note:** Use [Gmail App Passwords](https://support.google.com/accounts/answer/185833) for security (not your regular password).

## 🚀 Running the Application

Start the Flask development server:

```bash
python server.py
```

The application will run on `http://localhost:5000/`

## 📚 Routes

### GET `/`
- **Description:** Display the home page with all blog posts
- **Template:** `index.html`
- **Response:** HTML page listing all available blog posts

### GET `/about`
- **Description:** Display the about page
- **Template:** `about.html`
- **Response:** HTML page with information about the blog

### GET `/contact`
- **Description:** Display the contact form page
- **Template:** `contact.html`
- **Response:** HTML page with a form for user submissions

### POST `/form-entry`
- **Description:** Process contact form submissions and send email
- **Form Fields:** `name`, `email`, `phone`, `message`
- **Response:** Success message confirming form submission
- **Functionality:** Extracts form data and sends it via SMTP email

### GET `/post/<post_id>`
- **Description:** Display a specific blog post
- **Parameters:** `post_id` (integer) - The ID of the blog post
- **Template:** `post.html`
- **Response:** HTML page showing the detailed post content

## 🔧 Dependencies

- **Flask** (3.1.3+) - Web framework
- **Jinja2** (3.1.6+) - Template engine
- **Requests** (2.34.2+) - HTTP client for API calls
- **python-dotenv** - Environment variable management
- **Werkzeug** (3.1.8+) - WSGI utilities

See `requirements.txt` for complete dependency list.

## 📝 Key Learning Concepts

### Days 57-59: Template Fundamentals
1. **Jinja2 Template Syntax**
   - Variable interpolation: `{{ variable }}`
   - Control flow: `{% if %}, {% for %}`
   - Template inheritance: `{% extends %}, {% block %}`
   - Template includes: `{% include 'template.html' %}`

2. **Flask Template Rendering**
   - Using `render_template()` to pass data to templates
   - Passing context variables from routes to templates
   - Dynamic content rendering

3. **Dynamic Content**
   - Fetching data from external APIs
   - Rendering lists of items
   - Conditional rendering based on data

### Day 60: Form Processing & Email Automation
1. **HTML Form Handling**
   - Creating HTML forms with Bootstrap styling
   - Form input validation (required fields, input types)
   - Floating labels and responsive design

2. **Flask Form Processing**
   - Extracting form data using `request.form`
   - POST request handling with `@app.route(path, methods=['POST'])`
   - Form data validation and processing

3. **Email Automation**
   - SMTP protocol with Gmail
   - Sending automated emails from Flask application
   - Email formatting with form data
   - Secure credential management with environment variables

## 🌐 API Data Source

Blog posts are fetched from: `https://api.npoint.io/674f5423f73deab1e9a7`

The API returns a JSON array of blog post objects.

## 🔍 Example Usage

1. Visit `http://localhost:5000/` to see all blog posts
2. Click on any post or visit `http://localhost:5000/post/1` to view an individual post
3. The Jinja2 templates dynamically render the content based on the post data
4. Navigate to `/contact` to fill out and submit the contact form
5. Form submission sends an automated email to the configured email address

## 📖 Learning Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Jinja2 Documentation](https://jinja.palletsprojects.com/)
- [SMTP with Python](https://docs.python.org/3/library/smtplib.html)
- [100 Days of Python](https://github.com/Rishi-59/100Days-of-Python)

## 💡 Notes

- The application runs in debug mode for development
- API calls are made on each route request (consider caching for production)
- Template structure allows for easy extension with additional features
- Email credentials should never be committed to version control—use `.env` files
- Use Gmail App Passwords instead of regular account password for security

## 👨‍💻 Author

Part of the 100 Days of Code Learning Challenge by Rishi-59

---

**Learning Focus:** Days 57-60
- Days 57-59: Mastering Jinja2 Templating Engine in Flask
- Day 60: HTML Forms Processing & Email Automation with SMTP
