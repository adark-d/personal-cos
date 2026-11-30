import asyncio

from cos.agent import decide
from cos.policy import validate
from cos.scenarios import healthy_workplace, upcoming_meeting


async def run():
    scenarios = [
        ("Upcoming meeting", upcoming_meeting(), "schedule"),
        ("Healthy workplace", healthy_workplace(), "none"),
    ]

    for name, snapshot, expected in scenarios:
        decision = validate(await decide(snapshot, "monitor"))

        print(f"\nScenario: {name}")
        print(f"Expected: {expected}")
        print(f"Actual: {decision.kind}")
        print(decision.model_dump_json(indent=2))
        print("PASS" if decision.kind == expected else "FAIL")


def main():
    asyncio.run(run())
