from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "¡Hola EQUIPO 4!"

@app.route('/about
')
def about():
    return "Página About - Equipo de OSIEL VENTURA, VALERIA LOPEZ, IAN LEONID"

if __name__ == '__main__':
    app.run(debug=True)
