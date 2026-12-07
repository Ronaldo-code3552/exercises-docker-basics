import os
from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    return "<h1>Hola, soy Ronaldo 👋</h1><p>Esta es mi primera imagen desplegada en la nube.</p>"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)