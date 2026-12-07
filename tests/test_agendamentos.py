
import pytest
from agendamentos import agendamentos, cadastrar_agendamento


@pytest.fixture(autouse=True)
def limpar_agendamentos():
    agendamentos.clear()


def test_cadastrar_agendamento_com_sucesso():
    resultado = cadastrar_agendamento(
        "Ana", "Corte", "10/12/2026", "14:00", "Maria"
    )

    assert resultado["cliente"] == "Ana"
    assert resultado["status"] == "Agendado"
    assert len(agendamentos) == 1


def test_rejeitar_campos_vazios():
    with pytest.raises(ValueError):
        cadastrar_agendamento(
            " ", "Corte", "10/12/2026", "14:00", "Maria"
        )


def test_rejeitar_agendamento_duplicado():
    cadastrar_agendamento(
        "Ana", "Corte", "10/12/2026", "14:00", "Maria"
    )

    with pytest.raises(ValueError):
        cadastrar_agendamento(
            "João", "Coloração", "10/12/2026", "14:00", "Maria"
        )
