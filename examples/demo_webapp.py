#!/usr/bin/env python3
"""
Demo Web Application for Password Sniffing Demonstration
EDUCATIONAL USE ONLY - For authorized testing environments only
"""

from flask import Flask, request, render_template_string, redirect, url_for

app = Flask(__name__)

# Simple HTML template for demo login page
LOGIN_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Demo Login - IT Kurs</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 50px; }
        .warning { background-color: #ffcc00; padding: 10px; margin-bottom: 20px; }
        .form-group { margin: 10px 0; }
        input[type="text"], input[type="password"] { width: 200px; padding: 5px; }
    </style>
</head>
<body>
    <div class="warning">
        ⚠️ DEMO APPLICATION - Educational purposes only!
    </div>
    <h2>Demo Login Page</h2>
    <p>This is an intentionally insecure demo application for educational demonstration.</p>
    
    <form method="POST">
        <div class="form-group">
            <label>Username:</label><br>
            <input type="text" name="username" required>
        </div>
        <div class="form-group">
            <label>Password:</label><br>
            <input type="password" name="password" required>
        </div>
        <div class="form-group">
            <input type="submit" value="Login">
        </div>
    </form>
    
    <p><em>Note: All traffic can be captured and analyzed for educational purposes.</em></p>
</body>
</html>
"""

SUCCESS_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Login Success</title>
</head>
<body>
    <h2>Login Successful!</h2>
    <p>Username: {{ username }}</p>
    <p>This demonstrates how form data is transmitted.</p>
    <a href="/">Back to login</a>
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # In a real app, you'd validate credentials securely
        # This is just a demo showing how data is transmitted
        print(f"Demo login attempt - Username: {username}, Password: {password}")
        
        return render_template_string(SUCCESS_TEMPLATE, username=username)
    
    return render_template_string(LOGIN_TEMPLATE)

if __name__ == '__main__':
    print("⚠️  EDUCATIONAL DEMO ONLY - Use in authorized test environments!")
    print("Starting demo web application on http://localhost:5000")
    print("This application intentionally transmits data insecurely for demonstration.")
    
    # Run on all interfaces to allow network capture from other machines
    app.run(host='0.0.0.0', port=5000, debug=True)
