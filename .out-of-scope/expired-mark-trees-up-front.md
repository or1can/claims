# Making an expired mark's trees before the first reading

When the session reads an expired mark again, it passes the mark's
`kind` and `note` to the reading agent as context, and makes no trees
first. A past or superseded claim comes back `not checked`, naming the
line its trees are named from, and the session makes the trees with
`claims claim-trees` and sends the finding again, alone. So every
expired mark holding a past or superseded claim costs at least two
calls.

## Why this is out of scope

#297 asked for the trees to go with the first call. It came from #296,
where six marks expired by one fixup took four calls where two would
have done.

There is no source for the trees that is both right and safe:

- **The finding's own line, with the mark's stored kind.** This is
  right for a past claim only. A superseded claim's trees are named from
  the Status note or record saying it is replaced, not from the claim's
  line: `claim-trees` given the claim's line returns trees from before
  the claim existed. And a mark's `kind` is the unit's, the least
  settled of its claims' kinds, not any one claim's: current if any is,
  else intended, else superseded, and past only when every claim is
  past. Limited to `past` marks, it would act only when every claim in
  the unit is past. #296's own case, ADR 0021's Status, held past and
  superseded claims together, so it would not have saved that call.
- **Commits recorded on the mark.** Commits don't move, but the
  agent's contract binds a set of trees to a claim by the `file:line`
  they were named from, so a unit with several claims needs that line
  too. A mark that has expired has a diff behind it, which can move the
  line, and a moved line binds trees to the wrong claim. That is a
  current claim read at an old tree, the rejecting error under ADR 0022,
  and nothing mechanical catches it.
- **Trees with no line.** That changes the agent's contract, and a
  contract change has to be proven again by golden runs (ADR 0021),
  about 1,000 calls under ADR 0022's bar.
- **Commits parsed from the note.** Notes are free text.

Against all of these, the saving is one call per expired mark holding a
past or superseded claim, and the re-send it would save is already
correct.

Passing the `kind` and `note` was never the gap: the check-claims
skill's dispatch step already asks for both. #296's session didn't
pass them. Whether they anchor the agent to the old kind is measured
separately, in #319.

**What would reopen it:** cost tables, like #296's, showing expired
past or superseded marks read again often enough for the extra call to
matter, or a way to name each claim's trees that doesn't move with the
file.

## Prior requests

- #297: "Pass an expired mark's note and trees to the reading agent before the first call"
