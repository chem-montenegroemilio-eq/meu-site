from flask import Flask, render_template

app = Flask(__name__)

@app.route("/") # endereco sem nada (principal, imagino eu)
def home():
    return render_template('home.html')

@app.route("/ambiente1") # endereco sem nada (principal, imagino eu)
def teste():
    return "Teste vamo ver"


if __name__ == '__main__':
    app.run(debug=True) # o debug True faz que toda mudanca automaticamente eh implementada dentro do codigo

