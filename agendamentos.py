agendamentos = []

def cadastrar_agendamento(cliente, servico, data, horario, profissional):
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
