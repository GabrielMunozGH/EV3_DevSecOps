from flask import Flask, request
from markupsafe import escape

app = Flask(__name__)

@app.route("/")
def home():
    return "Aplicacion Segura"

@app.route("/login")
def login():
    usuario = escape(request.args.get("user",""))
    return f"Bienvenido {usuario}"

if __name__ == "__main__":
    app.run(debug=False)