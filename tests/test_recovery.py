import asyncio
from meshweaver.task_queue import PriorityTaskQueue
from meshweaver.retry_handler import TaskRecoveryManager

async def run_recovery_test():
    tq = PriorityTaskQueue()
    tid = await tq.enqueue(b"sample_serialized_job", priority=1)
    recovery = TaskRecoveryManager()
    backup = recovery.handle_node_failure("node-1", {"node-1": tid}, ["node-2", "node-3"])
    assert backup == "node-2"
    print(f"Task {tid} successfully recovered and routed to {backup}")

if __name__ == "__main__":
    asyncio.run(run_recovery_test())
Use code with caution.
