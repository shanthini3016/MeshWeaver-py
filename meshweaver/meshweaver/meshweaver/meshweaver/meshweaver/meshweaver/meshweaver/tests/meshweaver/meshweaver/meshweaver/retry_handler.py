import logging
from typing import List, Optional

class TaskRecoveryManager:
    """Re-assigns failed tasks to healthy backup nodes when a worker drops."""
    def __init__(self, max_attempts: int = 3):
        self.max_attempts = max_attempts
        self.failed_tasks = []

    def handle_node_failure(self, dead_node: str, active_tasks: dict, healthy_peers: List[str]) -> Optional[str]:
        if dead_node not in active_tasks or not healthy_peers:
            return None
        backup_node = healthy_peers[0]
        logging.warning(f"Re-routing task from dead node {dead_node} to {backup_node}")
        return backup_node
Use code with caution.
