import os
SLA_HOURS = {
    "low": 72,
    "medium": 24,
    "high": 8,
    "critical": 2,
}


def calculate_sla(priority, is_vip=False):
    if not isinstance(priority, str):
        raise TypeError("priority must be str")
    if not isinstance(is_vip, bool):
        raise TypeError("is_vip must be bool")

    priority = priority.strip().lower()
    if priority not in SLA_HOURS:
        raise ValueError("unknown priority")

    hours = SLA_HOURS[priority]
    if is_vip:
        hours //= 2
    return hours


def build_ticket(title, priority, is_vip=False):
    if not isinstance(title, str):
        raise TypeError("title must be str")
    if not isinstance(priority, str):
        raise TypeError("priority must be str")

    title = title.strip()
    if len(title) < 5 or len(title) > 80:
        raise ValueError("title length must be from 5 to 80")

    priority = priority.strip().lower()

    return {
        "title": title,
        "priority": priority,
        "sla_hours": calculate_sla(priority, is_vip),
        "status": "open",
    }


def remaining_hours(ticket, elapsed_hours):
    if elapsed_hours < 0:
        raise ValueError("elapsed_hours cannot be negative")
    return max(0, ticket["sla_hours"] - elapsed_hours)
