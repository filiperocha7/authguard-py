import json

import pytest

from authguard.parser import parse_file

CSV = """timestamp,username,ip,device_id,success,city,latitude,longitude
2026-12-21T12:05:00+00:00,ana.souza,187.10.20.30,ana-laptop,true,Niterói,-22.8833,-43.1036
2026-12-21T12:00:00+00:00,ana.souza,45.155.204.10,unknown,false,São Paulo,-23.5505,-46.6333
"""


def test_parse_csv_sorts_and_converts(tmp_path):
    path = tmp_path / "logins.csv"
    path.write_text(CSV, encoding="utf-8")

    events = parse_file(path)

    assert len(events) == 2
    assert events[0].success is False  # ordenado por horário
    assert events[1].success is True
    assert events[1].city == "Niterói"
    assert events[1].latitude == pytest.approx(-22.8833)


def test_parse_json(tmp_path):
    path = tmp_path / "logins.json"
    path.write_text(
        json.dumps(
            [
                {
                    "timestamp": "2026-12-21T12:00:00Z",
                    "username": "bruno.lima",
                    "ip": "187.10.20.31",
                    "device_id": "bruno-desktop",
                    "success": True,
                }
            ]
        ),
        encoding="utf-8",
    )

    events = parse_file(path)

    assert len(events) == 1
    assert events[0].username == "bruno.lima"
    assert events[0].timestamp.tzinfo is not None


def test_parse_rejects_unknown_format(tmp_path):
    path = tmp_path / "logins.txt"
    path.write_text("nada", encoding="utf-8")
    with pytest.raises(ValueError):
        parse_file(path)
