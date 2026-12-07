from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    return "<h1>Hola, soy Ronaldo 👋</h1><p>Esta es mi primera imagen publicada en Docker Hub.</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)