"""Leitura de eventos de login a partir de CSV ou JSON.

Formato esperado (um evento por linha/objeto):

    timestamp,username,ip,device_id,success,city,latitude,longitude
    2026-12-21T12:00:00+00:00,ana.souza,187.10.20.30,ana-laptop,true,Niterói,-22.8833,-43.1036

``city``, ``latitude`` e ``longitude`` são opcionais. Timestamps sem
timezone são interpretados como UTC.
"""

from __future__ import annotations

import csv
import json
from datetime import datetime, timezone
from pathlib import Path

from .models import LoginEvent

_TRUE_VALUES = {"true", "1", "yes", "sim"}


def _parse_timestamp(value: str) -> datetime:
    ts = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if ts.tzinfo is None:
        ts = ts.replace(tzinfo=timezone.utc)
    return ts


def _to_event(row: dict) -> LoginEvent:
    success = row["success"]
    if isinstance(success, str):
        success = success.strip().lower() in _TRUE_VALUES

    def _float_or_none(key: str) -> float | None:
        value = row.get(key)
        return float(value) if value not in (None, "") else None

    return LoginEvent(
        timestamp=_parse_timestamp(str(row["timestamp"])),
        username=str(row["username"]).strip(),
        ip=str(row["ip"]).strip(),
        device_id=str(row.get("device_id") or "unknown").strip(),
        success=bool(success),
        city=str(row.get("city") or "").strip(),
        latitude=_float_or_none("latitude"),
        longitude=_float_or_none("longitude"),
    )


def parse_csv(path: str | Path) -> list[LoginEvent]:
    with open(path, newline="", encoding="utf-8") as fh:
        return sorted(
            (_to_event(row) for row in csv.DictReader(fh)),
            key=lambda e: e.timestamp,
        )


def parse_json(path: str | Path) -> list[LoginEvent]:
    with open(path, encoding="utf-8") as fh:
        rows = json.load(fh)
    return sorted((_to_event(row) for row in rows), key=lambda e: e.timestamp)


def parse_file(path: str | Path) -> list[LoginEvent]:
    """Escolhe o parser pela extensão do arquivo (.csv ou .json)."""
    suffix = Path(path).suffix.lower()
    if suffix == ".csv":
        return parse_csv(path)
    if suffix == ".json":
        return parse_json(path)
    raise ValueError(f"formato não suportado: {suffix!r} (use .csv ou .json)")
