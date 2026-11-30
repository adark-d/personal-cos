from datetime import datetime, timedelta

from temporalio import workflow
from temporalio.common import RetryPolicy


async def act(name, args):
    return await workflow.execute_activity(
        name,
        args,
        start_to_close_timeout=timedelta(minutes=3),
        schedule_to_close_timeout=timedelta(minutes=10),
        retry_policy=RetryPolicy(maximum_attempts=3),
    )


async def cycle(objective, allow_schedule=True):
    key = workflow.info().workflow_id + ":" + workflow.info().run_id
    decision = await act("plan", {"id": key, "objective": objective})
    if decision["kind"] == "notify":
        await act("notify", {"id": key, "body": decision["objective"]})
    elif decision["kind"] == "schedule" and allow_schedule:
        await workflow.start_child_workflow(
            "TaskWorkflow",
            {
                "id": key + "-followup",
                "objective": decision["objective"],
                "execute_at": decision["execute_at"],
            },
            id=key + "-followup",
            parent_close_policy=workflow.ParentClosePolicy.ABANDON,
        )
    return decision["kind"]


@workflow.defn
class CycleWorkflow:
    @workflow.run
    async def run(self, objective: str):
        return await cycle(objective)


@workflow.defn
class TaskWorkflow:
    @workflow.run
    async def run(self, args: dict):
        await act("save_task", args)
        delay = datetime.fromisoformat(args["execute_at"]) - workflow.now()
        if delay.total_seconds() > 0:
            await workflow.sleep(delay)
        try:
            await act("finish", {"id": args["id"], "status": "running"})
            result = await cycle(args["objective"], allow_schedule=False)
            await act(
                "finish", {"id": args["id"], "status": "completed", "result": result}
            )
        except Exception:
            await act("finish", {"id": args["id"], "status": "failed"})
            raise
