# 0001. The cache

## Status

Accepted.

## Decision

`get` returns `None` for a key it doesn't hold. Every entry is written
to disk as it is stored, one file per key under the cache's directory.

## Consequences

A restart keeps the cache.
