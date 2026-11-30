"""When a failed job is tried again, and when it is given up on."""

import logging
import time

from relay.queue import dead_letter, push

log = logging.getLogger(__name__)

MAX_ATTEMPTS = 6
BASE_DELAY = 2  # seconds
MAX_DELAY = 600  # seconds


class PermanentError(Exception):
    """An error that trying the job again cannot fix."""


def should_retry(job, error):
    """Whether `job`, which has just raised `error`, is tried again."""
    if isinstance(error, PermanentError):
        return False
    return job.attempts < MAX_ATTEMPTS


def delay(attempt):
    """Seconds to wait before `attempt`, the second attempt being 2."""
    return min(BASE_DELAY * 2 ** (attempt - 2), MAX_DELAY)


def give_up(job, error):
    """End `job`, which will not be tried again."""
    dead_letter(job, error)


def after_failure(job, error):
    """Try `job` again after its wait, or give up on it."""
    if should_retry(job, error):
        time.sleep(delay(job.attempts + 1))
        push(job)
    else:
        give_up(job, error)
