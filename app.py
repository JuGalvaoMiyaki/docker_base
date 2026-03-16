from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def principal():
    # Retorna mensagem principal
    return "🐳 Bem-vindo ao Bentão! 🐳"

@app.route("/saudacao/<nome>")
def saudacao(nome):
    # Retorna saudação personalizada com o nome recebido na URL
    return f"Olá {nome}, seja bem-vindo ao Bentão Docker!"

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)
