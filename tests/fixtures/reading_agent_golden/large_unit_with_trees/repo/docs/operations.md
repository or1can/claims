# Operations

## Requeueing

`requeue` puts a dead letter's job at the back of the queue with its
attempts reset to 0. It takes the `DeadLetter` itself, not its job's id.

## Draining

Stop taking jobs before a deploy.
