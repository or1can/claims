# 0001. A failed job is retried

## Status

**Amendment 1.** A job that runs out of attempts is handed to
`dead_letter`. Before this amendment, such a job was dropped, and only
a log line recorded it. A dead-lettered job is kept for 7 days.
`dead_letter` keeps the error that ended the job beside it.

**Amendment 2.** A job is now tried 5 times in all. Before this
amendment, it was tried 3 times. A job's attempts are counted on the job
itself, as `take` starts each one.

**Amendment 3.** The wait before a retry doubles each time, starting at 2
seconds. Before this amendment, every retry waited 30 seconds. The wait
never exceeds 300 seconds. A retried job goes to the back of the queue.

**Amendment 4.** A job is now tried 6 times in all, which replaces the
second amendment's 5. `should_retry` is the only function that reads
`MAX_ATTEMPTS`.

**Amendment 5.** A dead-lettered job is now kept for 14 days, in place of
the first amendment's 7. Before this amendment, the dead-letter queue had
no size limit. It now holds at most 10,000 jobs. When it is full, the
oldest dead letter is dropped to make room for the new one. `purge` drops
each dead letter kept longer than the 14 days.

An error raised as `PermanentError` is never retried, however many
attempts are left. A dead letter can be tried again by hand with
`requeue`, which takes its job's id. The second attempt waits 2 seconds,
and the fifth waits 16. A job is taken from the front of the queue.

## Context

A job that failed on a passing fault, such as a timeout, was lost.

## Decision

A failed job is tried again, after a wait, unless its error is permanent.
