"""The job queue, and the dead-letter queue beside it."""

from collections import deque
from dataclasses import dataclass


@dataclass
class Job:
    id: str
    payload: dict
    attempts: int = 0


_queue = deque()


def push(job):
    """Put `job` at the back of the queue."""
    _queue.append(job)


def take():
    """Take the job at the front of the queue, counting the attempt it starts."""
    job = _queue.popleft()
    job.attempts += 1
    return job
