from flask import Flask

app = Flask(__name__)

# Home route
@app.route('/')
def home():
    return "Welcome to Subtraction App"

# Subtraction route
@app.route('/sub/<int:a>/<int:b>')
def subtract(a, b):
    result = a - b
    return f"The subtraction of {a} and {b} is {result}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002, debug=True)
