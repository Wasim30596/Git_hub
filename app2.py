from flask import Flask

app = Flask(__name__)

# Home page
@app.route('/')
def home():
    return "Welcome to App2 Flask Application"

# Second page
@app.route('/add/<int:a>/<int:b>')
def add(a, b):
    result = a + b
    return f"The addition of {a} and {b} is {result}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)
