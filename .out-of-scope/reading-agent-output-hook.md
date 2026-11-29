# A hook that holds the reading agent to its array-alone output

The plugin doesn't enforce the reading agent's output shape. Its
contract asks for one JSON array and nothing else in the final message,
but no `SubagentStop` hook blocks the agent from stopping when it sends
something else. The session checks the output instead, after the agent
has stopped.

## Why this is out of scope

#305 asked for the hook. It was filed from #302's triage, before #299's
`claims.cli check-reading` existed, while nothing on the real path
noticed a broken reply unless no array came back at all.

With `check-reading`, a broken reply can't reach a mark:

- **An array behind a fence or prose** is still read.
  `claims.reading.extract_array` takes the first JSON value in the
  message, and `check-reading` ignores whether it stood alone. ADR 0022
  counts this as `format`: recorded only, at no cost.
- **No array at all**, a bare object or JSON that doesn't parse, leaves
  every finding sent without an object. `check-reading` flags each as
  `matching`, and the check-claims skill's step 4 re-sends it alone
  before anything is marked. ADR 0022 counts this as a caught problem: it
  costs a re-send, never a wrong mark.

So the hook could only save the re-send, and only when no array came
back. In ADR 0022's runs, after #304 fixed the contract's output
example, that happened in none of 600 readings alone, and in one call
of 200 at size 10, where the array held a trailing comma.

Against that small saving, the hook would cost:

- **A hook in every consuming project**, acting on a subagent's output,
  which none of the plugin's other hooks does. It would rest on behaviour
  Claude Code's docs leave unconfirmed: that `SubagentStop`'s input
  carries `last_assistant_message`, that a block's `reason` reaches the
  agent, and how a matcher on `claims:reading-agent` is anchored.
- **A path the bar can't measure.** The golden harness runs with
  `--safe-mode`, which turns hooks off, so a batch size would be proven
  without the hook while the real path ran with it. Asking the agent to
  answer again once its reading is done could change a verdict, which
  would need its own golden runs to rule out.

**What would reopen it:** real readings or golden runs where replies
with no array become common enough that re-sending them costs more than
proving the hook would, or where a format slip reaches a mark that
`check-reading` didn't flag.

## Prior requests

- #305: "Enforce the reading agent's array-alone output with a SubagentStop hook"
