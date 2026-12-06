from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template_string("""
    <h1>Agenda do Salão</h1>
    <h2>Bem-vindo ao sistema!</h2>
    <p>Organize os clientes, serviços e horários do salão.</p>
    <ul>
        <li>Cadastro de clientes</li>
        <li>Cadastro de serviços</li>
        <li>Registro de agendamentos</li>
        <li>Consulta da agenda</li>
    </ul>
    """)

if __name__ == "__main__":
    app.run(debug=True)
