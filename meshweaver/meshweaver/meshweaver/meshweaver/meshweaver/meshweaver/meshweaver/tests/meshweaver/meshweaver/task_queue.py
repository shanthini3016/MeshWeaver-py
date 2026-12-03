import asyncio
import time
import uuid

class PriorityTaskQueue:
    """Manages pending compute tasks with automatic retry tracking."""
    def __init__(self, max_retries: int = 3):
        self.queue = asyncio.PriorityQueue()
        self.max_retries = max_retries

    async def enqueue(self, func_bytes: bytes, priority: int = 5):
        task_id = str(uuid.uuid4())[:8]
        task_item = {
            "task_id": task_id,
            "payload": func_bytes,
            "retries": 0,
            "created_at": time.time()
        }
        await self.queue.put((priority, task_item))
        return task_id

    async def dequeue(self):
        _, task_item = await self.queue.get()
        return task_item
Use code with caution.
