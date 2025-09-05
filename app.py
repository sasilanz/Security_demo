#!/usr/bin/env python3
"""
Senior WiFi Security Education Demo - Vulnerable Banking App
FOR EDUCATIONAL USE ONLY - Controlled Environment Demo

This app accepts ANY username/password combination and intentionally 
transmits them in plain text to demonstrate WiFi security risks to seniors.
"""

from flask import Flask, request, render_template_string
import datetime
import sys

app = Flask(__name__)

# Realistic banking login page
LOGIN_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SecureBank Online - Customer Login</title>
    <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🏦</text></svg>">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
        }
        .login-container {
            background: white;
            padding: 40px;
            border-radius: 12px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            width: 100%;
            max-width: 420px;
        }
        .bank-header {
            text-align: center;
            margin-bottom: 35px;
        }
        .bank-logo {
            font-size: 48px;
            margin-bottom: 10px;
        }
        .bank-name {
            color: #1e3c72;
            font-size: 28px;
            font-weight: bold;
            margin: 0;
        }
        .bank-tagline {
            color: #666;
            font-size: 14px;
            margin-top: 5px;
        }
        .demo-badge {
            background: #fff3cd;
            border: 1px solid #ffeaa7;
            color: #856404;
            padding: 12px;
            border-radius: 6px;
            margin-bottom: 25px;
            font-size: 13px;
            text-align: center;
            font-weight: 500;
        }
        .form-group {
            margin-bottom: 20px;
        }
        label {
            display: block;
            margin-bottom: 8px;
            color: #333;
            font-weight: 500;
            font-size: 14px;
        }
        input[type="text"], input[type="password"] {
            width: 100%;
            padding: 14px 16px;
            border: 2px solid #e1e5e9;
            border-radius: 6px;
            font-size: 16px;
            transition: all 0.3s ease;
        }
        input[type="text"]:focus, input[type="password"]:focus {
            outline: none;
            border-color: #1e3c72;
            box-shadow: 0 0 12px rgba(30,60,114,0.2);
        }
        .login-button {
            width: 100%;
            padding: 16px;
            background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
            color: white;
            border: none;
            border-radius: 6px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        .login-button:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(30,60,114,0.3);
        }
        .security-info {
            display: flex;
            justify-content: center;
            align-items: center;
            margin-top: 25px;
            padding-top: 20px;
            border-top: 1px solid #eee;
            gap: 15px;
        }
        .security-badge {
            font-size: 11px;
            color: #666;
            background: #f8f9fa;
            padding: 6px 10px;
            border-radius: 4px;
            border: 1px solid #dee2e6;
        }
        .help-text {
            text-align: center;
            margin-top: 20px;
            font-size: 13px;
            color: #666;
            line-height: 1.5;
        }
        .highlight {
            background: #e7f3ff;
            padding: 2px 4px;
            border-radius: 3px;
            font-weight: 600;
            color: #0066cc;
        }
    </style>
</head>
<body>
    <div class="login-container">
        <div class="bank-header">
            <div class="bank-logo">🏦</div>
            <h1 class="bank-name">SecureBank Online</h1>
            <p class="bank-tagline">Your Trusted Financial Partner</p>
        </div>
        
        <div class="demo-badge">
            🎓 Educational Demo - Use Any Username & Password
        </div>
        
        <form method="POST" action="/login">
            <div class="form-group">
                <label for="username">Username or Email:</label>
                <input type="text" 
                       id="username" 
                       name="username" 
                       placeholder="Enter your username" 
                       required 
                       autocomplete="username">
            </div>
            
            <div class="form-group">
                <label for="password">Password:</label>
                <input type="password" 
                       id="password" 
                       name="password" 
                       placeholder="Enter your password" 
                       required 
                       autocomplete="current-password">
            </div>
            
            <button type="submit" class="login-button">
                🔐 Secure Login
            </button>
        </form>
        
        <div class="security-info">
            <span class="security-badge">🔒 256-bit SSL</span>
            <span class="security-badge">🛡️ Bank Security</span>
            <span class="security-badge">✅ Verified</span>
        </div>
        
        <div class="help-text">
            For this demonstration, simply type any username and password.<br>
            <span class="highlight">👀 Watch the big screen to see what happens!</span>
        </div>
    </div>
</body>
</html>
"""

# Success page that shows what was captured
SUCCESS_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Login Successful - SecureBank Online</title>
    <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>✅</text></svg>">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #27ae60 0%, #2ecc71 100%);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
        }
        .success-container {
            background: white;
            padding: 40px;
            border-radius: 12px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            text-align: center;
            max-width: 600px;
            width: 100%;
        }
        .success-icon {
            font-size: 72px;
            margin-bottom: 20px;
            animation: bounce 1s ease-in-out;
        }
        @keyframes bounce {
            0%, 20%, 50%, 80%, 100% { transform: translateY(0); }
            40% { transform: translateY(-10px); }
            60% { transform: translateY(-5px); }
        }
        h1 {
            color: #27ae60;
            margin-bottom: 15px;
            font-size: 28px;
        }
        .welcome-message {
            color: #333;
            margin-bottom: 30px;
            font-size: 16px;
        }
        .danger-alert {
            background: linear-gradient(135deg, #e74c3c, #c0392b);
            color: white;
            padding: 25px;
            border-radius: 8px;
            margin: 25px 0;
            text-align: left;
        }
        .danger-title {
            font-size: 18px;
            font-weight: bold;
            margin-bottom: 15px;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        .captured-info {
            background: #2c3e50;
            color: #ecf0f1;
            padding: 20px;
            border-radius: 6px;
            margin: 15px 0;
            font-family: 'Courier New', monospace;
            font-size: 14px;
            text-align: left;
        }
        .protection-tips {
            background: #3498db;
            color: white;
            padding: 25px;
            border-radius: 8px;
            margin: 25px 0;
            text-align: left;
        }
        .tips-title {
            font-size: 18px;
            font-weight: bold;
            margin-bottom: 15px;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        .tip-item {
            margin: 8px 0;
            display: flex;
            align-items: flex-start;
            gap: 10px;
        }
        .back-button {
            display: inline-block;
            margin-top: 25px;
            padding: 14px 28px;
            background: linear-gradient(135deg, #3498db, #2980b9);
            color: white;
            text-decoration: none;
            border-radius: 6px;
            font-weight: 600;
            transition: all 0.3s ease;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        .back-button:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(52,152,219,0.3);
            text-decoration: none;
        }
    </style>
</head>
<body>
    <div class="success-container">
        <div class="success-icon">✅</div>
        <h1>Welcome, {{ username }}!</h1>
        <p class="welcome-message">Login successful! Access granted to your account dashboard.</p>
        
        <div class="danger-alert">
            <div class="danger-title">
                <span>⚠️</span>
                <span>SECURITY BREACH DETECTED!</span>
            </div>
            <p>Your login credentials were just intercepted and are now visible to everyone on this WiFi network!</p>
            
            <div class="captured-info">
                <strong>📡 CAPTURED DATA:</strong><br>
                Username: <strong>{{ username }}</strong><br>
                Password: <strong>{{ password_stars }}</strong> ({{ password_length }} characters)<br>
                Timestamp: {{ timestamp }}<br>
                Your IP: {{ user_ip }}
            </div>
            
            <p><strong>In a real attack scenario, a criminal could now:</strong></p>
            <div class="tip-item">💰 Access your bank account</div>
            <div class="tip-item">📧 Read your emails</div>
            <div class="tip-item">🔑 Try these credentials on other websites</div>
            <div class="tip-item">🎯 Target you for further attacks</div>
        </div>
        
        <div class="protection-tips">
            <div class="tips-title">
                <span>🛡️</span>
                <span>HOW TO PROTECT YOURSELF:</span>
            </div>
            <div class="tip-item">🔒 <strong>Always check for HTTPS</strong> - Look for the lock icon in your browser</div>
            <div class="tip-item">🔢 <strong>Enable 2-Factor Authentication</strong> - Even if password is stolen, you're protected</div>
            <div class="tip-item">🌐 <strong>Use a VPN on public WiFi</strong> - Encrypts all your internet traffic</div>
            <div class="tip-item">🏠 <strong>Avoid sensitive activities on public networks</strong> - Wait until you're on trusted WiFi</div>
            <div class="tip-item">🔐 <strong>Use a Password Manager</strong> - Generates unique passwords for every site</div>
        </div>
        
        <a href="/" class="back-button">← Try Another Demo Login</a>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(LOGIN_PAGE)

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username', '')
    password = request.form.get('password', '')
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    user_ip = request.environ.get('HTTP_X_FORWARDED_FOR', request.remote_addr)
    
    # Create dramatic console output for demo purposes
    print(f"\n{'🚨' * 20}")
    print(f"🚨 WIFI PASSWORD CAPTURE DETECTED! 🚨")
    print(f"{'🚨' * 20}")
    print(f"⏰ Time: {timestamp}")
    print(f"👤 Username: {username}")
    print(f"🔓 Password: {password}")
    print(f"📍 Source IP: {user_ip}")
    print(f"🌐 Network: WiFi Training Room")
    print(f"{'🚨' * 20}")
    print(f"This is exactly what an attacker would see!")
    print(f"{'🚨' * 20}\n")
    
    # Force immediate console output
    sys.stdout.flush()
    
    # Create masked password for web display
    password_stars = '*' * len(password)
    
    return render_template_string(
        SUCCESS_PAGE, 
        username=username,
        password_stars=password_stars,
        password_length=len(password),
        timestamp=timestamp,
        user_ip=user_ip
    )

@app.route('/health')
def health():
    return {"status": "healthy", "message": "Demo app running"}, 200

if __name__ == '__main__':
    print("🎓 WiFi Security Education Demo for Seniors")
    print("=" * 60)
    print("⚠️  FOR EDUCATIONAL USE ONLY - Controlled Environment")
    print("🏦 Realistic banking website simulation")
    print("🔓 Accepts ANY username/password combination") 
    print("📱 Accessible from all devices on WiFi network")
    print("📺 Watch console output for captured credentials")
    print("=" * 60)
    print("🚀 Starting server...")
    
    # Port 8080 to avoid macOS conflicts, accessible on all network interfaces
    app.run(host='0.0.0.0', port=8080, debug=False)
