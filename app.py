from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    return "Hello, PaaS! Лабораторная работа №2. Студент: Даньшин А.Е. Бз-ИСиТ-41"

if __name__ == "__main__":
    app.run()