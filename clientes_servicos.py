clientes = []
servicos = []

def cadastrar_cliente(nome, telefone):
    cliente = {
        "id": len(clientes) + 1,
        "nome": nome,
        "telefone": telefone
    }

    clientes.append(cliente)
    return cliente


def cadastrar_servico(nome, duracao, preco):
    servico = {
        "id": len(servicos) + 1,
        "nome": nome,
        "duracao": duracao,
        "preco": preco
    }

    servicos.append(servico)
    return servico
