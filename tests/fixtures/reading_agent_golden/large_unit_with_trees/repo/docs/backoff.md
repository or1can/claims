# Waiting

## Backoff

A retry waits 2 seconds, then 4, then 8, doubling each time. No wait is
longer than 10 minutes.

## Giving up

A job that keeps failing ends in the dead-letter queue.

## History

`delay` used to return the same wait whatever attempt it was given.
