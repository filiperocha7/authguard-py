"""Regras de detecção de anomalias em logins.

Cada regra recebe a lista de eventos (ordenada por horário) e devolve
uma lista de ``Alert``. As regras são funções puras: não leem arquivos,
não acessam rede e não guardam estado — isso facilita testar cada uma
isoladamente.

Próxima tarefa (Dia 1): implementar ``detect_brute_force`` e
``detect_credential_stuffing``. Os testes em ``tests/test_rules.py``
descrevem o comportamento esperado.
"""

from __future__ import annotations

from .models import Alert, LoginEvent


def detect_brute_force(
    events: list[LoginEvent],
    max_failures: int = 10,
    window_minutes: int = 15,
) -> list[Alert]:
    """Muitas falhas do mesmo usuário, do mesmo IP, em janela curta.

    Esperado: um alerta por (usuário, IP) que atingir ``max_failures``
    falhas dentro de qualquer janela de ``window_minutes`` minutos.
    O risk_score cresce com o número de falhas (teto 100).
    """
    raise NotImplementedError("tarefa do Dia 1: implementar detect_brute_force")


def detect_credential_stuffing(
    events: list[LoginEvent],
    min_users: int = 4,
    window_minutes: int = 30,
) -> list[Alert]:
    """Um IP tentando muitos usuários diferentes em janela curta.

    Esperado: um alerta por IP que tentar pelo menos ``min_users``
    usuários distintos (com falha) dentro de ``window_minutes``.
    """
    raise NotImplementedError("tarefa do Dia 1: implementar detect_credential_stuffing")
