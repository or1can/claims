"""The job queue, and the dead-letter queue beside it."""

import time
from collections import deque
from dataclasses import dataclass, field

RETENTION_DAYS = 14
DEAD_LETTER_LIMIT = 10_000


@dataclass
class Job:
    id: str
    payload: dict
    attempts: int = 0


@dataclass
class DeadLetter:
    job: Job
    error: str
    at: float = field(default_factory=time.time)


class DeadLetterFull(Exception):
    """The dead-letter queue holds `DEAD_LETTER_LIMIT` jobs already."""


_queue = deque()
_dead = []


def push(job):
    """Put `job` at the back of the queue."""
    _queue.append(job)


def take():
    """Take the job at the front of the queue, counting the attempt it starts."""
    job = _queue.popleft()
    job.attempts += 1
    return job


def dead_letter(job, error):
    """Keep `job`, which ended on `error`, in the dead-letter queue."""
    if len(_dead) >= DEAD_LETTER_LIMIT:
        raise DeadLetterFull(job.id)
    _dead.append(DeadLetter(job, repr(error)))


def requeue(job_id):
    """Put the dead letter of the job `job_id` back on the queue."""
    for i, letter in enumerate(_dead):
        if letter.job.id == job_id:
            del _dead[i]
            letter.job.attempts = 0
            push(letter.job)
            return
    raise KeyError(job_id)


def purge(now=None):
    """Drop every dead letter older than `RETENTION_DAYS`."""
    now = time.time() if now is None else now
    cutoff = now - RETENTION_DAYS * 24 * 60 * 60
    _dead[:] = [letter for letter in _dead if letter.at >= cutoff]
