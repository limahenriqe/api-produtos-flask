from flask import Flask

app = Flask(__name__)

@app.get("/")
def home():
    return {
        "mensagem": "API funcionando",
        "curso": "Helm + Kubernetes"
    }

app.run(host="0.0.0.0", port =5000)
