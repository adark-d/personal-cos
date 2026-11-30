import asyncio
from datetime import timedelta

from temporalio.client import (
    Client,
    Schedule,
    ScheduleActionStartWorkflow,
    ScheduleCalendarSpec,
    ScheduleIntervalSpec,
    ScheduleRange,
    ScheduleSpec,
)

from cos.config import QUEUE, settings


async def main():
    c = await Client.connect(settings.temporal_address)
    specs = {
        "monitor": ScheduleSpec(
            intervals=[ScheduleIntervalSpec(every=timedelta(minutes=30))]
        ),
        "daily": ScheduleSpec(
            calendars=[ScheduleCalendarSpec(hour=[ScheduleRange(8)])],
            time_zone_name=settings.owner_timezone,
        ),
        "weekly": ScheduleSpec(
            calendars=[
                ScheduleCalendarSpec(
                    day_of_week=[ScheduleRange(5)], hour=[ScheduleRange(16)]
                )
            ],
            time_zone_name=settings.owner_timezone,
        ),
    }
    for name, spec in specs.items():
        await c.create_schedule(
            "cos-" + name,
            Schedule(
                action=ScheduleActionStartWorkflow(
                    "CycleWorkflow", name, id="cos-" + name, task_queue=QUEUE
                ),
                spec=spec,
            ),
        )


if __name__ == "__main__":
    asyncio.run(main())
