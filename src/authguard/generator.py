"""Gerador de eventos de login sintéticos.

Gera um cenário reproduzível (mesma seed = mesmos eventos) com:

- logins normais de usuários conhecidos, em horário comercial,
  a partir dos dispositivos e IPs habituais de cada um;
- um ataque de força bruta contra um usuário (muitas falhas seguidas);
- um ataque de credential stuffing (um IP tentando muitos usuários).

Os ataques injetados são os casos que as regras de detecção precisam
encontrar. Como a seed é fixa por padrão, os testes conseguem afirmar
exatamente o que deve ser detectado.
"""

from __future__ import annotations

import random
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone

from .models import LoginEvent

# (cidade, latitude, longitude) — coordenadas aproximadas, só para o
# cenário sintético (a regra de "viagem impossível" usa a distância).
CITIES = {
    "Niterói": (-22.8833, -43.1036),
    "Rio de Janeiro": (-22.9068, -43.1729),
    "São Paulo": (-23.5505, -46.6333),
    "Belo Horizonte": (-19.9167, -43.9345),
    "Curitiba": (-25.4284, -49.2733),
}


@dataclass(frozen=True)
class _UserProfile:
    username: str
    city: str
    ip: str
    device_id: str
    usual_hour: int  # hora típica do primeiro login do dia


_PROFILES = [
    _UserProfile("ana.souza", "Niterói", "187.10.20.30", "ana-laptop", 9),
    _UserProfile("bruno.lima", "Rio de Janeiro", "187.10.20.31", "bruno-desktop", 8),
    _UserProfile("carla.melo", "São Paulo", "201.55.10.40", "carla-laptop", 10),
    _UserProfile("diego.reis", "Belo Horizonte", "201.55.10.41", "diego-notebook", 9),
    _UserProfile("elisa.prado", "Curitiba", "177.90.5.60", "elisa-laptop", 8),
    _UserProfile("fabio.nunes", "Rio de Janeiro", "177.90.5.61", "fabio-desktop", 11),
]


def _event(
    timestamp: datetime,
    profile: _UserProfile,
    success: bool,
    ip: str | None = None,
    device_id: str | None = None,
    city: str | None = None,
) -> LoginEvent:
    city = city or profile.city
    lat, lon = CITIES[city]
    return LoginEvent(
        timestamp=timestamp,
        username=profile.username,
        ip=ip or profile.ip,
        device_id=device_id or profile.device_id,
        success=success,
        city=city,
        latitude=lat,
        longitude=lon,
    )


def generate_events(
    seed: int = 42,
    days: int = 7,
    start: datetime | None = None,
    inject_attacks: bool = True,
) -> list[LoginEvent]:
    """Gera a lista de eventos sintéticos, ordenada por horário."""
    rng = random.Random(seed)
    start = start or datetime(2026, 12, 15, tzinfo=timezone.utc)

    events: list[LoginEvent] = []

    # Logins normais: cada usuário entra 1-3 vezes por dia, perto do
    # horário habitual, quase sempre com sucesso.
    for day in range(days):
        for profile in _PROFILES:
            for _ in range(rng.randint(1, 3)):
                ts = start + timedelta(
                    days=day,
                    hours=profile.usual_hour + rng.randint(0, 6),
                    minutes=rng.randint(0, 59),
                )
                success = rng.random() > 0.05  # 5% de erro de digitação
                events.append(_event(ts, profile, success))

    if inject_attacks:
        events.extend(_brute_force_attack(start + timedelta(days=days - 1, hours=3)))
        events.extend(_credential_stuffing_attack(start + timedelta(days=days - 1, hours=4)))

    return sorted(events, key=lambda e: e.timestamp)


def _brute_force_attack(base: datetime) -> list[LoginEvent]:
    """25 falhas contra ana.souza em ~12 minutos, de um IP desconhecido."""
    target = _PROFILES[0]
    return [
        _event(
            base + timedelta(seconds=30 * i),
            target,
            success=False,
            ip="45.155.204.10",
            device_id="unknown-device",
            city="São Paulo",
        )
        for i in range(25)
    ]


def _credential_stuffing_attack(base: datetime) -> list[LoginEvent]:
    """Um IP tentando todos os usuários, 3 falhas cada, em poucos minutos."""
    events = []
    for i, profile in enumerate(_PROFILES):
        for attempt in range(3):
            events.append(
                _event(
                    base + timedelta(seconds=20 * (i * 3 + attempt)),
                    profile,
                    success=False,
                    ip="91.240.118.77",
                    device_id="unknown-device",
                    city="Curitiba",
                )
            )
    return events
