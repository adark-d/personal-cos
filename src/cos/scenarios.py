from datetime import UTC, datetime, timedelta


def upcoming_meeting() -> dict:
    start = datetime.now(UTC) + timedelta(hours=20)

    return {
        "meetings": [
            {
                "id": "meeting-2",
                "title": "Quarterly project review",
                "start_at": start.isoformat(),
                "preparation_required": True,
                "preparation_status": "not_started",
                "preparation_minutes": 60,
            }
        ],
        "issues": [],
        "email": [],
        "pull_requests": [],
    }


def healthy_workplace() -> dict:
    return {
        "meetings": [],
        "issues": [
            {
                "id": "DEMO-20",
                "status": "completed",
            }
        ],
        "email": [],
        "pull_requests": [],
    }
