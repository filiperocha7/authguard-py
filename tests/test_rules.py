"""Testes das regras do Dia 1.

Estão marcados como xfail enquanto as regras não forem implementadas:
a suíte fica verde, e quando a implementação ficar pronta o xfail
estrito avisa para remover o marcador.
"""

import pytest

from authguard.generator import generate_events
from authguard.rules import detect_brute_force, detect_credential_stuffing

pytestmark = pytest.mark.xfail(raises=NotImplementedError, strict=True)


def test_detects_injected_brute_force():
    alerts = detect_brute_force(generate_events())
    assert len(alerts) == 1
    alert = alerts[0]
    assert alert.rule == "brute_force"
    assert alert.username == "ana.souza"
    assert alert.event_count >= 25
    assert alert.risk_score >= 70


def test_no_brute_force_in_normal_traffic():
    assert detect_brute_force(generate_events(inject_attacks=False)) == []


def test_detects_injected_credential_stuffing():
    alerts = detect_credential_stuffing(generate_events())
    assert len(alerts) == 1
    assert alerts[0].rule == "credential_stuffing"
    assert alerts[0].risk_score >= 60


def test_no_credential_stuffing_in_normal_traffic():
    assert detect_credential_stuffing(generate_events(inject_attacks=False)) == []
