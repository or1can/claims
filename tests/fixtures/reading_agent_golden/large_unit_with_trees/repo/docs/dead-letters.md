# Dead letters

## Capacity

The dead-letter queue holds at most 10,000 jobs. When it is full,
`dead_letter` refuses the new job and raises `DeadLetterFull`.

## Retention

Nothing is kept forever.
