from flask import Flask, jsonify
import os

app = Flask(__name__)

livros = [
    {"id":1,"nome":"Principe","escritor":"Machiavel"},
    {"id":2,"nome":"A Republica","escritor":"Platão"},
    {"id":2,"nome":"Bronze Age Mindset","escritor":"BAP"}
]

@app.route("/")
def home():
    return (livros)

@app.route("/livros", methods=["GET"])
def listar_livros():
    return jsonify(livros)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)