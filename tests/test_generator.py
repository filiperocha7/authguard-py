from collections import Counter

from authguard.generator import generate_events


def test_generator_is_deterministic():
    assert generate_events(seed=42) == generate_events(seed=42)


def test_events_are_sorted_by_timestamp():
    events = generate_events()
    assert events == sorted(events, key=lambda e: e.timestamp)


def test_brute_force_burst_is_present():
    events = generate_events()
    failures = Counter(
        (e.username, e.ip) for e in events if not e.success
    )
    # O ataque injetado: 25 falhas contra ana.souza de um IP estranho.
    assert failures[("ana.souza", "45.155.204.10")] == 25


def test_credential_stuffing_is_present():
    events = generate_events()
    users_from_attacker_ip = {
        e.username for e in events if e.ip == "91.240.118.77" and not e.success
    }
    assert len(users_from_attacker_ip) == 6


def test_without_attacks_most_logins_succeed():
    events = generate_events(inject_attacks=False)
    success_rate = sum(e.success for e in events) / len(events)
    assert success_rate > 0.9
