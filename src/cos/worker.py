import asyncio

from temporalio.client import Client
from temporalio.worker import Worker

from cos.activities import finish, notify, plan, save_task
from cos.config import QUEUE, settings
from cos.workflows import CycleWorkflow, TaskWorkflow


async def main():
    client = await Client.connect(settings.temporal_address)
    await Worker(
        client,
        task_queue=QUEUE,
        workflows=[CycleWorkflow, TaskWorkflow],
        activities=[plan, notify, save_task, finish],
    ).run()


if __name__ == "__main__":
    asyncio.run(main())
