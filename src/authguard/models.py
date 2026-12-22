"""Modelos de dados do authguard-py.

Um ``LoginEvent`` é o registro de uma tentativa de login. Todos os dados
usados neste projeto são sintéticos: nenhum dado real de usuário é
coletado ou processado.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class LoginEvent:
    """Uma tentativa de login (bem-sucedida ou não)."""

    timestamp: datetime  # sempre com timezone (UTC)
    username: str
    ip: str
    device_id: str
    success: bool
    city: str = ""
    latitude: float | None = None
    longitude: float | None = None

    def __post_init__(self) -> None:
        if self.timestamp.tzinfo is None:
            raise ValueError("timestamp precisa ter timezone (use UTC)")
        if not self.username:
            raise ValueError("username não pode ser vazio")
        if not self.ip:
            raise ValueError("ip não pode ser vazio")


@dataclass(frozen=True)
class Alert:
    """Um alerta gerado por uma regra de detecção."""

    rule: str  # ex.: "brute_force"
    username: str
    risk_score: int  # 0 a 100
    summary: str  # descrição curta, legível por humanos
    first_seen: datetime
    last_seen: datetime
    event_count: int

    def __post_init__(self) -> None:
        if not 0 <= self.risk_score <= 100:
            raise ValueError("risk_score deve estar entre 0 e 100")
