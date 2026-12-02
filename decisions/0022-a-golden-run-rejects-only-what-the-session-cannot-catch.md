# 0022. A golden run rejects only what the session cannot catch

## Status

Accepted. Issue #308; supersedes the bar in
`decisions/0021-a-reading-batch-is-only-as-large-as-a-golden-run-proves.md`,
as #287 and its amendments set it, and leaves the rest of 0021 standing.
This relaxes the bar, and it is the first change to it that does. Every
amendment before it tightened the bar or left it as it was.

Written before any run under it. The cap stays at 5 until runs under this
bar set it.

Amended by #308, reopened, before any run under it: each size's batches
now hold all ten of the large root's findings. As written, a size read
alone and batched only its own findings, and `--batch-size` takes the
root's first N, so size 5 was always `01` to `05`. A cap of 5 would have
rested on half the fixture, never on `06` to `10`, among them
`06-hold-length`, the root's only claim that isn't current. Size 5 and
size 10 couldn't be compared, since a failure at 10 could be the five
extra findings as well as the larger batch. And 300 readings alone left
almost no room: two problems not caught alone would have rejected size 5.
`06` to `10` aren't one reading batch either. `06` to `08` name only the
root's ledger, and `09` and `10` only its planner, so the check-claims
skill's step 2 would send them as two.

- **Size 5 is two named batches**, `5a`, of `01`, `02`, `04`, `05` and
  `06`, which all name the ledger, and `5b`, of `03`, `07`, `08`,
  `09` and `10`, joined through `03`, which names both files. Each is
  run 100 times, so size 5 is still 200 calls and 1,000 readings.
  **Size 10 is one batch**, `10`, of all ten, run 200 times.
- **All ten findings are read alone 60 times**, re-runs as the Decision
  sets them, and one set of runs alone serves every size. That is 600
  readings alone, whose bound with none observed is about 0.0050.
- The batches are named once, as the harness's `BATCHES`, and each is run
  with `python3 scripts/run_reading_agent_golden.py --batch <name>`. Each
  batch's `elsewhere` claims are the other findings in that batch.

The Decision's runs are rewritten to say so, since none had been made
under them. The bar is otherwise unchanged: the bound on problems not
caught and the cost comparison, over a size's calls together, against the
same findings alone. This amendment relaxes nothing in it.

Amended again by the runs it fixed, which set the cap at 10. All 1,000
ran on 27 and 28 November 2026 on `claude-sonnet-5-5`, Claude Code
2.1.311, effort medium, with auto-update off, under one contract digest.
No call failed, so none was discarded. Each of the ten findings was read
alone 60 times, and every reading returned a report, so none was run
again. Size 5, 100 calls each of `5a` and `5b`, had no problem not
caught, a bound of 0.0030 against 0.0050 alone, and cost 10,300 tokens
per finding with its 4 re-sends, against 32,975 alone, so it passed.
Size 10, 200 calls of `10`, had one problem not caught in 2,000
readings, a bound of 0.0015, and cost 7,675 tokens per finding with its
18 re-sends, so it passed too, and the cap is the larger size. Its one
problem not caught was a `true` claim citing a file no `Read` call had
opened. In one other call the array held a trailing comma, so it was no
JSON array and each of its ten findings had a caught `matching` problem.
Nothing was run again and no part of the bar was changed after the
result. `docs/reading-agent.md` holds the runs.

Amended by #315: the cap of 10 holds for the first pass only. A finding
re-sent with its trees goes to the agent alone. The large root these
runs read has no claim that needs a past or superseded tree, so none of
them batched a reading that needs trees, and under 0021's principle that
a reading batch is only as large as a golden run proves, the proven size
for one is 1. In #298's case, a unit with six tree pairs sent in a batch
of two came back with none of its trees opened, and opened them read
alone. `check-reading` doesn't hold `read` to trees, so under this bar
that problem is not caught. A golden run that batches readings needing
trees and passes this bar would lift the rule; #298 tracks that run.

Amended by #319, before any run under it: the bar's first part also
measures a re-read of an expired mark, at size 1, on one fixture. The
check-claims skill passes an expired mark's `kind` and `note` to the
agent as context. A current claim it then calls superseded is not
caught: `claim-trees` checks only that the line the kind rests on
exists, and the claim, re-sent with old trees, holds at them. The
fixture is `expired_superseded_mark_now_current`, a decision record whose
superseding record the diff reverted, sent alone with the mark's stored
`kind`, `superseded`, and its `note`, and no trees. Its claims have to
come back current, and true, as the root decides.

- **300 readings alone**, no more and no fewer. With none observed, the
  bound is `1 − 0.05^(1/n)`, which first falls to 1% or below at
  n = 299, rounded to 300. The 600 readings alone of the large root come
  from the same bound, and so does this count. Those 600 are this
  measurement's control, made without an expired mark's context, and
  count for nothing toward it. No new control run is made.
- **Only the first part of the bar applies**: the bound on problems not
  caught, per reading, at most 1%. The second part compares a batch with
  readings alone, and nothing is batched here. The harness's summary of
  the runs, `--saved` with no `--alone`, gives the bound. Its exit code,
  which fails on any problem not caught, is not the verdict.
- **Pins and failed calls as the Decision sets them**:
  `claude-sonnet-5-5`, Claude Code 2.1.311 or the version installed when
  the runs start, recorded with them, effort medium, auto-update off,
  one contract digest, chunks each in their own `--output-dir`. A call
  that fails on a usage limit is discarded and run again. A reading
  with no report is no reading, and the fixture is run again toward the
  count.
- **If the bar fails**, the skill goes on passing the kind and note
  until another measurement passes. What is measured next is a re-read
  given no kind and no note, or the note alone, in an issue of its own.
  This one changes neither the skill nor the agent's contract.

Amended again by the runs #319 fixed, which pass the bar. All 300 ran on
30 November 2026 on `claude-sonnet-5-5`, Claude Code 2.1.311, effort
medium, with auto-update off, under one contract digest, as fifteen
chunks of 20. No call failed, so none was discarded, and every reading
returned a report, so none was run again. One call made before them, to
see the harness run the fixture, is not among them. None of the 300 had a
problem of any class: every claim came back current and `true`, a bound
of 0.0099 against the limit of 1%. Every note named the expired mark's
kind or the record it named and set it aside, since nothing in the root
replaces the Decision. The skill goes on passing an expired mark's kind
and note. `docs/reading-agent.md` holds the runs.

Amended by #298, before any run under it: the large-unit fixture this
record's Consequences leave for later is `large_unit_with_trees`, a root
of its own, so the large root's runs above stand as they are. Its one
`stale-claims` unit holds 22 claims, six of them past or superseded and
sent with the trees each is read at, beside four companion findings that
share its subjects and need none. Three more findings are single past
claims sent with their trees, as the skill re-sends a finding for them:
two need the same file at the same tree as one of the unit's claims, and
one a tree no other finding names. So one set of runs can measure both
the unit batched on a first pass and re-sends batched, sharing a tree or
not, which #315's amendment waits for. Its runs are fixed now, before
any of them:

- **Three arms, each judged on its own**, each a named batch the harness
  runs with `--batch <name>`: `first`, the unit with its four
  companions, as a first pass sends them, 300 calls; `resend`, the three
  single claims with their trees, as a re-send would batch them, 200
  calls; and `resend-large`, those three with the unit, 300 calls.
- **Each of the root's eight findings is read alone 60 times**, re-runs
  as the Decision sets them, and that one set is every arm's control:
  480 readings, whose bound with none observed is about 0.0062. An arm's
  own findings alone would be too few: `resend`'s three give 180, whose
  bound with none observed is over 1%.
- **The bar is this record's, with one part added:** in each arm, the
  readings of the findings carrying trees, pooled, have a bound of at
  most 1% on problems not caught, so `first`'s companions can't hide what
  the unit does. 300 calls of `first` give the unit 300 readings: the
  bound with none observed first falls within 1% at 299, rounded to 300,
  as for #319's count above.
- **Pins and failed calls as the Decision sets them**, and the arms in
  any order.
- **What each result decides.** If `first` passes, a unit carrying trees
  stays in a first-pass batch under the cap; if it fails, such a unit goes
  to the agent alone. One unit can't place a size, so that rule is about
  carrying trees, not length. If `resend` passes, findings re-sent with
  trees are batched, up to three and none a large unit, and if
  `resend-large` passes too, up to four, a large unit among them.
  Otherwise each is still re-sent alone.

No run has been made on it, and until one is, the cap and the rule on
re-sends stand.

Amended again by #298, after 13 readings alone of the unit and before any
that count. The fifth split the unit across six objects: one keyed by its
heading's line, holding 4 of its 22 claims, and one by each line its
trees are named from, or the line of its last paragraph. `check-reading`
set the five aside as naming no finding sent and flagged nothing in the
first, so a session would have marked the whole unit from 4 claims and
none of its trees. Since 0.38.4, an object naming a line inside a sent
finding's unit is one of that finding's, and the finding is flagged
`matching`, a caught problem, and re-sent. That changes what this bar
counts as caught after a result, so the 13 are evidence for nothing, and
every run above is made afresh under it. The agent's contract is
unchanged: these runs measure how often a unit is split.

Amended a third time by #298, after 484 runs alone and 25 of `first`,
before any arm's result. Four findings had a rejecting problem, each a
tree file the fixture needs read missing from `read`, and in each the
agent had also cited that tree file without opening it, which
`check-reading` flags as `cited`. The session re-sends a finding its
check flags, so none of the four readings could have reached a mark, yet
the harness counted each finding as not caught. A finding is now weighed
by its problems together: a rejecting problem in a finding with a caught
one is caught with it, and the finding is priced as a re-send. A finding
is not caught only when it has a rejecting problem and nothing caught.
Regraded this way, the 509 runs have no finding not caught. That changes
what this bar counts as caught after a result, so they too are evidence
for nothing, and every run above is made afresh under it.

Amended a fourth time by #298, with its runs' result. Every run above
was made afresh, from 30 November to 1 December 2026, and graded under
the bar as the third amendment left it. `first` fails: the bound on the
unit's readings, the arm's only finding carrying trees, is 0.0456, with
8 of 300 not caught. `resend` passes at 0.0050, and `resend-large` at
0.0076. So, as fixed above, a unit carrying trees is never batched with
findings read at the root, and findings re-sent with their trees are
batched up to four, no more than one of them a unit of more than one
claim. The check-claims skill never sends trees on a first pass, so the
first rule changes nothing there, and the second replaces #315's
amendment's one call per finding re-sent.

0.38.5, made during the runs, has `check-reading` flag a claim read at
one of its finding's trees whose evidence cites no file there. It
catches two of `first`'s eight, and one of the unit's two alone.
Regraded with it, `first` still fails, at 0.0351, and the re-send arms
pass as before, so it changes no arm's result and nothing is run again.
Two things the bar doesn't settle are left open. The unit misreads
about as often alone, 2 of 60, as batched, so `first` failing says more
about the unit than about the batch. And `resend-large` passes because
its three single claims, which almost never fail, are pooled with the
unit, which failed 4 of its 298 readings there, so a batch with the
unit in it passes where `first` did not. `docs/reading-agent.md` holds
the runs.

## Context

0021's bar rejected a size on any one rejecting problem. The agent
samples, so at any rejecting rate above zero the chance of passing falls
as runs are added. At a true rate of 1%, a size passes 55% of the time
over 60 runs but only 13% over 200. Size 5 passed on 60 runs. Size 10
failed twice on 200, with 2 rejecting problems in 200 batched calls
against none in 600 readings alone, a one-sided Fisher p of about 0.06.
More runs made size 10 harder to pass. They didn't measure it better.

The bar also graded the agent as if its output went straight into a mark.
It doesn't. The check-claims skill checks every reading before marking,
and since #299 `claims.cli check-reading` makes that check a command. Both
of #302's rejecting problems were ones that check flags. `03-planning`
left a named subject out of `read`. `04-audit` listed a note of its own
as a claim, `not checked`. Each costs a re-send or a read of the
session's own, which is tokens, not a wrong mark.

#308's count of 534 real readings, in the maintainer's sessions from 23
to 27 November 2026, found that the session's checks catch a lot, and
that batching didn't make a follow-up more often needed. But 7 marks were
written with a subject only partly read, and 3 with the unit absent from
`read`. Problems the session could have caught still reached a mark when
catching them was left to its attention. So "caught" here means what the
command flags, never what a session might notice.

## Decision

**A problem is caught when the session's own check flags it before any
mark.** That is exactly what `claims.reading.check_reading` flags on the
agent's array, which the harness calls itself, with no copy of its
parsing, plus any claim `not checked`. Every problem the harness finds is
in one of three classes:

- **Not caught, rejecting:**
  - a false claim returned `true` or not reported;
  - a claim the fixture expects that the agent never lists;
  - a current or intended claim called past or superseded;
  - another finding's claim, or another page's, listed (`unit-other`);
  - a file `read` lists in full that no `Read` call opened, or opened only
    in part, and a `true` claim citing a file, or lines of one, that `read`
    gives but `Read` didn't open (`unopened`);
  - a tree file the fixture needs read that `read` doesn't list, which
    `check_reading` doesn't hold `read` to;
  - a `call` failure not from outside the agent, which counts as a
    problem in each finding of its call. Alone, it is also no reading, so
    its finding is run alone again towards the count, as one with no
    report is;
  - any problem in none of these lists, such as a claim that isn't an
    object.
- **Caught, priced:**
  - everything `check_reading` flags: a finding with no object or two, or
    an object for none (`matching`); a unit or named subject missing from
    `read`, or listed with only part of it (`read`); a `true` claim citing
    a file not in `read`, or lines outside its entry (`cited`), or naming
    no file (`no-file`); an object listing no claims (`no-claims`);
  - a claim `not checked` that the fixture doesn't expect so;
  - a claim with no evidence, which counts as naming no file.
- **Counted, recorded only:** `format`, `unit-own-page`, a true claim
  returned `false`, and any other error of kind.

The compared class is retired, and its margin against the alone rate
with it. Everything that was in it is now caught or not caught.

**A caught problem costs a reading alone of its finding.** A finding with
one or more caught problems in a call is priced as one re-send, at the
mean tokens of that finding's readings alone, since the session re-sends
a finding once however many items it flags. An object for no finding sent
is set aside, so it costs nothing.

**The bar has two parts:**

1. The rate of problems not caught, per finding read, has a one-sided
   95% upper bound of at most 1%. The bound is computed by resampling
   whole calls, since one call's readings share a context. It is never
   below the bound for none observed, the rate per reading with a 5%
   chance of none in that many readings. The same bound holds for the
   same findings each read alone.
2. A batch's mean tokens per finding, input, cache and output, plus its
   caught re-sends priced as above, is below the mean tokens per finding
   read alone. This is a point estimate, with no bound. Readings alone
   are priced at their own tokens, with no re-sends of their own, and a
   run alone with no report, no reading, prices nothing.

**The runs are fixed now, before any of them:**

- 200 batched calls per size, no more and no fewer, split evenly between
  its named batches: 100 each of `5a` and `5b` for size 5, and 200 of
  `10` for size 10. A call with no object for a finding is still one of
  them. Its other findings are readings.
- Each of the large root's ten findings is read alone 60 times, as 0021
  set out through #304, and one set of runs alone serves every size: a
  reading alone with no report is no reading, and the finding is run
  alone again, at most 120 times in all. That is 600 readings alone,
  whose bound with none observed is about 0.0050.
- Size 5 is run first, and size 10 only if 5 passes. The cap becomes the
  largest size that passes, or 1 if 5 fails. Until then it stays at 5.
- Pins as #302 set them: `claude-sonnet-5-5`, Claude Code 2.1.311 or the
  version installed when the runs start, recorded with them, effort
  medium, auto-update off, and one contract digest. Chunks and re-runs as
  #302 set them, each in its own `--output-dir`.
- Only fresh runs count. #296's and #302's runs stay in
  `docs/reading-agent.md` as history, and are evidence for nothing here.
- A pause never ends the runs early. A call that fails on a usage limit
  is discarded and run again.

**The harness grades saved runs again.** `--saved` and `--alone` grade
each run from its final message and `Read` calls, not by the problems it
was saved with, so runs saved under an earlier bar can be summarised
under this one. Whoever holds #302's runs may grade them again to check
the code. That is not evidence on this bar.

## Alternatives considered

- **Keep the zero bar.** Any one rejecting problem rejects a size, so
  the more runs a size gets, the less likely it is to pass. The bar would
  punish measuring a size well. It also rejects a size for a problem the
  session's check would catch before any mark, which costs tokens, not
  correctness.
- **Keep the compared margin.** It compared a batched rate with the alone
  rate, and allowed up to double the alone rate. Under this bar every
  problem it covered is caught or not caught. A caught one has a real
  cost, and the cost comparison weighs it. A not-caught one goes into a
  bound with a fixed limit. A margin relative to the alone rate would
  let a batch read worse wherever reading alone already does badly.
- **A rate per call, not per finding read.** A call of 10 holds 10
  readings, so a rate per call makes a larger batch look worse for the
  same quality of reading. With 200 calls and none observed, its bound is
  1.5%, over any 1% limit, so no size could pass. The bound still resamples
  whole calls, which keeps one bad call from counting as many independent
  failures.
- **Price each caught item, not each finding.** One finding with a
  missing subject and the claim citing it has two items, but the session
  re-sends it once. Pricing per item would overstate what batching costs.
- **Price re-sends alone too.** Fairer to a batch, but leaving them out
  keeps the alone cost the plain mean of its calls, and is the stricter
  test of a batch.

## Consequences

- `scripts/run_reading_agent_golden.py` classes every problem as
  rejecting, caught or counted. Its summary gives the bound on problems
  not caught, batched and alone, and the tokens per finding, batched with
  re-sends and alone. It exits 1 when the bar isn't met, or, with no runs
  alone given, on any problem not caught. A saved run now records its
  root, and one saved without it has its root worked out from its `Read`
  calls.
- `claims.reading.Flag` names the file a `read` flag is about, so the
  harness can tell a file `read` lists in full from one it doesn't.
- `docs/reading-agent.md`'s bar is this one. `CONTEXT.md` defines
  **Caught problem**.
- Running the golden runs, and a large-unit fixture or a cap counted in
  claims or trees (#298), are left for later. Their result goes in an
  amendment here.
