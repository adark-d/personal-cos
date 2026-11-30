import asyncio
from datetime import timedelta

from temporalio.client import (
    Client,
    Schedule,
    ScheduleActionStartWorkflow,
    ScheduleAlreadyRunningError,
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
        schedule_id = f"cos-{name}"

        try:
            await c.create_schedule(
                schedule_id,
                Schedule(
                    action=ScheduleActionStartWorkflow(
                        "CycleWorkflow",
                        name,
                        id=schedule_id,
                        task_queue=QUEUE,
                    ),
                    spec=spec,
                ),
            )
            print(f"Created: {schedule_id}")

        except ScheduleAlreadyRunningError:
            print(f"Already exists: {schedule_id}")


if __name__ == "__main__":
    asyncio.run(main())
