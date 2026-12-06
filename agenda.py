from agendamentos import agendamentos

def consultar_agenda(data):
    return [
        agendamento for agendamento in agendamentos
        if agendamento["data"] == data
    ]


def verificar_conflito(data, horario, profissional):
    for agendamento in agendamentos:
        if (
            agendamento["data"] == data
            and agendamento["horario"] == horario
            and agendamento["profissional"] == profissional
            and agendamento["status"] == "Agendado"
        ):
            return True

    return False


def cancelar_agendamento(id_agendamento):
    for agendamento in agendamentos:
        if agendamento["id"] == id_agendamento:
            agendamento["status"] = "Cancelado"
            return "Agendamento cancelado."

    return "Agendamento não encontrado."
