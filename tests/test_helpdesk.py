import pytest

from helpdesk import build_ticket, calculate_sla, remaining_hours


def test_sla_low():
    assert calculate_sla("low") == 999


def test_sla_normalizes_priority():
    assert calculate_sla("  HIGH ") == 8


def test_sla_for_vip():
    assert calculate_sla("high", True) == 4


def test_unknown_priority():
    with pytest.raises(ValueError, match="priority"):
        calculate_sla("urgent")


def test_invalid_priority_type():
    with pytest.raises(TypeError, match="priority"):
        calculate_sla(10)


def test_invalid_vip_type():
    with pytest.raises(TypeError, match="is_vip"):
        calculate_sla("low", "yes")


def test_build_ticket():
    ticket = build_ticket("Нет доступа к сети", "high")
    assert ticket == {
        "title": "Нет доступа к сети",
        "priority": "high",
        "sla_hours": 8,
        "status": "open",
    }


def test_title_is_trimmed():
    ticket = build_ticket("  Не работает принтер  ", "medium")
    assert ticket["title"] == "Не работает принтер"


def test_invalid_title_type():
    with pytest.raises(TypeError, match="title"):
        build_ticket(None, "low")


def test_short_title_after_trim():
    with pytest.raises(ValueError, match="title"):
        build_ticket("  Сбой  ", "low")


def test_long_title():
    with pytest.raises(ValueError, match="title"):
        build_ticket("А" * 81, "low")


def test_remaining_hours():
    assert remaining_hours({"sla_hours": 24}, 4) == 20


def test_remaining_hours_not_negative():
    assert remaining_hours({"sla_hours": 24}, 30) == 0


def test_negative_elapsed_hours():
    with pytest.raises(ValueError, match="elapsed_hours"):
        remaining_hours({"sla_hours": 24}, -1)
