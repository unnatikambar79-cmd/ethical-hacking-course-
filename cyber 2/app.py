from flask import Flask, request, render_template

app = Flask(__name__)

# Sample sensitive data (demo only, not real!)
SAMPLE_USERNAME = "admin"
SAMPLE_PASSWORD = "password123"
API_KEY = "12345-ABCDE-SECRET"
IP_ADDRESS = "192.168.1.10"

@app.route('/')
def home():
    return render_template("login.html")

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get("username")
    password = request.form.get("password")

    if username == SAMPLE_USERNAME and password == SAMPLE_PASSWORD:
        return f"<h3>Welcome {username}!</h3><p>API_KEY: {API_KEY}</p><p>Server IP: {IP_ADDRESS}</p>"
    else:
        return "<h3>Invalid credentials!</h3>"

if __name__ == "__main__":
    app.run(debug=True)
    