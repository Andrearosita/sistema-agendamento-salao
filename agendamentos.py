
agendamentos = []

def cadastrar_agendamento(cliente, servico, data, horario, profissional):
    campos = (cliente, servico, data, horario, profissional)

    if not all(
        isinstance(campo, str) and campo.strip()
        for campo in campos
    ):
        raise ValueError("Preencha todos os campos do agendamento.")

    for agendamento in agendamentos:
        if (
            agendamento["data"] == data
            and agendamento["horario"] == horario
            and agendamento["profissional"] == profissional
            and agendamento["status"] == "Agendado"
        ):
            raise ValueError("Este profissional já possui um agendamento nesse horário.")

    agendamento = {
        "id": len(agendamentos) + 1,
        "cliente": cliente,
        "servico": servico,
        "data": data,
        "horario": horario,
        "profissional": profissional,
        "status": "Agendado"
    }

    agendamentos.append(agendamento)
    return agendamento
