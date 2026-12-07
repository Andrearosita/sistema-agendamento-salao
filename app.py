
from flask import Flask, render_template_string, request, redirect, url_for, flash

from clientes_servicos import (
    clientes,
    servicos,
    cadastrar_cliente,
    cadastrar_servico
)

from agendamentos import (
    agendamentos,
    cadastrar_agendamento
)

from agenda import consultar_agenda, cancelar_agendamento

app = Flask(__name__)
app.secret_key = "salao-chave-local"


HTML = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Agenda do Salão</title>

    <style>
        * {
            box-sizing: border-box;
        }

        body {
            font-family: Arial, sans-serif;
            background: #f8f1f5;
            color: #352631;
            margin: 0;
            padding: 20px;
            line-height: 1.5;
        }

        header, section {
            background: white;
            max-width: 950px;
            margin: 18px auto;
            padding: 22px;
            border-radius: 12px;
            box-shadow: 0 2px 8px #00000012;
        }

        header {
            background: #7b315d;
            color: white;
        }

        h1, h2 {
            margin-top: 0;
        }

        nav {
            display: flex;
            flex-wrap: wrap;
            gap: 12px;
            margin-top: 18px;
        }

        nav a {
            color: white;
            font-weight: bold;
        }

        label {
            display: block;
            margin-top: 12px;
            font-weight: bold;
        }

        input, select {
            width: 100%;
            padding: 11px;
            margin-top: 5px;
            border: 1px solid #777;
            border-radius: 6px;
            font-size: 16px;
        }

        button {
            background: #7b315d;
            color: white;
            border: 0;
            padding: 11px 16px;
            margin-top: 14px;
            border-radius: 6px;
            cursor: pointer;
            font-size: 16px;
        }

        button:hover {
            background: #57203f;
        }

        a {
            color: #7b315d;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 12px;
        }

        th, td {
            border: 1px solid #ccc;
            padding: 10px;
            text-align: left;
        }

        th {
            background: #f0e2eb;
        }

        .mensagem {
            padding: 10px;
            background: #e8f5e9;
            border-left: 4px solid #287a35;
            margin: 10px 0;
        }

        .alto-contraste {
            background: #000;
            color: #fff;
        }

        .alto-contraste header,
        .alto-contraste section {
            background: #000;
            color: #fff;
            border: 2px solid #fff;
        }

        .alto-contraste input,
        .alto-contraste select,
        .alto-contraste th,
        .alto-contraste td {
            background: #000;
            color: #fff;
            border: 2px solid #fff;
        }

        .alto-contraste button {
            background: #ff0;
            color: #000;
            border: 2px solid #fff;
            font-weight: bold;
        }

        .alto-contraste a {
            color: #ff0;
        }

        .alto-contraste .mensagem {
            background: #000;
            border: 2px solid #ff0;
        }

        button:focus, a:focus, input:focus, select:focus {
            outline: 3px solid #e09a00;
            outline-offset: 3px;
        }

        .pular {
            position: absolute;
            left: -9999px;
        }

        .pular:focus {
            position: static;
        }

        @media (max-width: 600px) {
            body {
                padding: 8px;
            }

            header, section {
                padding: 15px;
            }

            table {
                font-size: 13px;
            }

            th, td {
                padding: 6px;
            }
        }
    </style>
</head>

<body>

<a class="pular" href="#conteudo">Pular para o conteúdo principal</a>

<header>
    <h1>Agenda do Salão</h1>
    <p>Organize clientes, serviços e horários em um só lugar.</p>

    <button id="contraste" type="button"
        aria-pressed="false"
        onclick="alternarContraste()">
        Ativar alto contraste
    </button>

    <nav aria-label="Navegação principal">
        <a href="#clientes">Clientes</a>
        <a href="#servicos">Serviços</a>
        <a href="#agendamentos">Agendamentos</a>
        <a href="#agenda">Agenda</a>
    </nav>
</header>

<main id="conteudo">

{% with mensagens = get_flashed_messages() %}
    {% for mensagem in mensagens %}
        <div class="mensagem" role="status">{{ mensagem }}</div>
    {% endfor %}
{% endwith %}

<section id="clientes">
    <h2>Cadastro de clientes</h2>

    <form method="POST">
        <input type="hidden" name="acao" value="cliente">

        <label for="nome_cliente">Nome do cliente</label>
        <input id="nome_cliente" name="nome" required>

        <label for="telefone">Telefone</label>
        <input id="telefone" name="telefone" required>

        <button type="submit">Cadastrar cliente</button>
    </form>

    <h3>Clientes cadastrados</h3>

    <ul>
    {% for cliente in clientes %}
        <li>{{ cliente.nome }} - {{ cliente.telefone }}</li>
    {% else %}
        <li>Nenhum cliente cadastrado.</li>
    {% endfor %}
    </ul>
</section>

<section id="servicos">
    <h2>Cadastro de serviços</h2>

    <form method="POST">
        <input type="hidden" name="acao" value="servico">

        <label for="nome_servico">Nome do serviço</label>
        <input id="nome_servico" name="nome" required>

        <label for="duracao">Duração em minutos</label>
        <input id="duracao" name="duracao" type="number" min="1" required>

        <label for="preco">Preço em reais</label>
        <input id="preco" name="preco" type="number"
            min="0" step="0.01" required>

        <button type="submit">Cadastrar serviço</button>
    </form>

    <h3>Serviços cadastrados</h3>

    <ul>
    {% for servico in servicos %}
        <li>{{ servico.nome }} - {{ servico.duracao }} minutos - R$ {{ "%.2f"|format(servico.preco) }}</li>
    {% else %}
        <li>Nenhum serviço cadastrado.</li>
    {% endfor %}
    </ul>
</section>

<section id="agendamentos">
    <h2>Novo agendamento</h2>

    <form method="POST">
        <input type="hidden" name="acao" value="agendamento">

        <label for="cliente">Cliente</label>
        <select id="cliente" name="cliente" required>
            <option value="">Selecione um cliente</option>
            {% for cliente in clientes %}
                <option value="{{ cliente.nome }}">{{ cliente.nome }}</option>
            {% endfor %}
        </select>

        <label for="servico">Serviço</label>
        <select id="servico" name="servico" required>
            <option value="">Selecione um serviço</option>
            {% for servico in servicos %}
                <option value="{{ servico.nome }}">{{ servico.nome }}</option>
            {% endfor %}
        </select>

        <label for="data">Data</label>
        <input id="data" name="data" type="date" required>

        <label for="horario">Horário</label>
        <input id="horario" name="horario" type="time" required>

        <label for="profissional">Profissional</label>
        <input id="profissional" name="profissional" required>

        <button type="submit">Registrar agendamento</button>
    </form>
</section>

<section id="agenda">
    <h2>Consulta da agenda</h2>

    <form method="GET">
        <label for="data_consulta">Consultar por data</label>
        <input id="data_consulta" name="data" type="date"
            value="{{ data_consulta }}">
        <button type="submit">Consultar agenda</button>
    </form>

    <h3>
        {% if data_consulta %}
            Agendamentos de {{ data_consulta }}
        {% else %}
            Todos os agendamentos
        {% endif %}
    </h3>

    <table>
        <thead>
            <tr>
                <th>Cliente</th>
                <th>Serviço</th>
                <th>Data</th>
                <th>Horário</th>
                <th>Profissional</th>
                <th>Status</th>
                <th>Ação</th>
            </tr>
        </thead>

        <tbody>
        {% for item in agenda %}
            <tr>
                <td>{{ item.cliente }}</td>
                <td>{{ item.servico }}</td>
                <td>{{ item.data }}</td>
                <td>{{ item.horario }}</td>
                <td>{{ item.profissional }}</td>
                <td>{{ item.status }}</td>
                <td>
                    {% if item.status == "Agendado" %}
                    <form method="POST">
                        <input type="hidden" name="acao" value="cancelar">
                        <input type="hidden" name="id"
                            value="{{ item.id }}">
                        <button type="submit">Cancelar</button>
                    </form>
                    {% else %}
                        -
                    {% endif %}
                </td>
            </tr>
        {% else %}
            <tr>
                <td colspan="7">Nenhum agendamento encontrado.</td>
            </tr>
        {% endfor %}
        </tbody>
    </table>
</section>

</main>

<script>
function alternarContraste() {
    const ativado = document.body.classList.toggle("alto-contraste");
    const botao = document.getElementById("contraste");

    botao.setAttribute("aria-pressed", ativado);
    botao.textContent = ativado
        ? "Desativar alto contraste"
        : "Ativar alto contraste";

    localStorage.setItem("altoContraste", ativado);
}

window.addEventListener("DOMContentLoaded", function() {
    if (localStorage.getItem("altoContraste") === "true") {
        document.body.classList.add("alto-contraste");
        document.getElementById("contraste").setAttribute(
            "aria-pressed", "true"
        );
        document.getElementById("contraste").textContent =
            "Desativar alto contraste";
    }
});
</script>

</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def inicio():

    if request.method == "POST":
        acao = request.form.get("acao")

        try:
            if acao == "cliente":
                cadastrar_cliente(
                    request.form["nome"].strip(),
                    request.form["telefone"].strip()
                )
                flash("Cliente cadastrado com sucesso!")

            elif acao == "servico":
                cadastrar_servico(
                    request.form["nome"].strip(),
                    int(request.form["duracao"]),
                    float(request.form["preco"])
                )
                flash("Serviço cadastrado com sucesso!")

            elif acao == "agendamento":
                cadastrar_agendamento(
                    request.form["cliente"],
                    request.form["servico"],
                    request.form["data"],
                    request.form["horario"],
                    request.form["profissional"].strip()
                )
                flash("Agendamento registrado com sucesso!")

            elif acao == "cancelar":
                resultado = cancelar_agendamento(
                    int(request.form["id"])
                )
                flash(resultado)

        except ValueError as erro:
            flash(str(erro))

        return redirect(url_for("inicio"))

    data_consulta = request.args.get("data", "")

    if data_consulta:
        agenda = consultar_agenda(data_consulta)
    else:
        agenda = agendamentos

    return render_template_string(
        HTML,
        clientes=clientes,
        servicos=servicos,
        agenda=agenda,
        data_consulta=data_consulta
    )


if __name__ == "__main__":
    app.run(debug=True)
