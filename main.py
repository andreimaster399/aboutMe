from flask import Flask
app = Flask(__name__)


@app.route('/')
def hello():
    return f"Привет, я Андрей. <br> Я занимаюсь програмированием 1 год"

app.run(debug=True)
