# Handing the reading agent a unit's sentences and its kind evidence

The reading agent is given a finding's unit and works out two things for
itself: which sentences in the unit are its claims, and each claim's
kind. The session doesn't split the unit into sentences first, and
doesn't supply a decision record's section as evidence of kind.

## Why this is out of scope

#310 asked for both, split out of #299. They target two errors from
#296's golden runs: kind, in `06-hold-length` alone, and listing claims,
in `01-holds` and `02-support` at size 10.

Neither error decides anything any more. Under ADR 0022's bar, sizes 5
and 10 both passed at medium effort (v0.38.2, #314), and the cap is 10
findings:

- **Kind.** `06-hold-length`'s decision record claims came back intended
  rather than current, or current rather than intended. That is
  **counted, recorded only**: neither sends a claim to an old tree, so
  neither can reach a wrong mark. What would matter is a current or
  intended claim called past or superseded, which is rejecting, and the
  runs had none.
- **Listing claims.** Batched readings listed 1.78 claims per finding
  against 1.80 alone. Neither size had a rejecting problem from a claim
  that was never listed.

Both moves change the agent's contract, and a contract change has to be
proven again by golden runs (ADR 0021): about 1,000 calls under ADR
0022's bar. That is a high price for errors that cost no marks.

One use was left: a claim count the session could compute before
dispatch, so that #298 could cap a reading batch on claims. That doesn't
need this change. The session can count a unit's sentences or lines
itself, without the agent's contract moving. The failure #298 cites is
unopened trees anyway, and trees are known before a re-send.

**What would reopen it:** a golden run, such as #298's large-unit runs,
in which large units lose claims, meaning a claim the fixture expects is
never listed, a problem not caught. Splitting the unit into sentences
before the agent reads it is then the obvious fix to measure.

## Prior requests

- #310: "Supply kind evidence and a unit's sentences to the reading agent before it reads"
