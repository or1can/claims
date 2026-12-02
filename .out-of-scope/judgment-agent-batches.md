# A batch of judgment-agent candidates that share subjects

The check-claims skill sends `claims:judgment-agent` one candidate per
call, never batched, even when several candidates cite the same name.
The reading agent reads a batch of findings that share subjects, up to
ADR 0022's cap of 10, but that cap doesn't carry over to the judgment
agent.

## Why this is out of scope

#277 asked whether the judgment agent should follow the reading agent
once #274 let that agent read a batch. Since then the reading agent's
cap has been proven: #281, #284, #287, #289, #308 and #298 built an
isolated harness that reports every problem, named batches from one
root, re-sends with trees and a bar measured against each finding read
alone, and then ran it. ADR 0022's runs alone were 1,000 live calls.
A cap for the judgment agent would need the same work again, and more:

- **Its harness has none of it.** `scripts/run_judgment_agent_golden.py`
  has 3 fixtures, one call each. It appends the contract to Claude
  Code's default system prompt, so the user's hooks and `CLAUDE.md`
  come along, and it stops at the first problem. It has no batched
  mode and no repeats.
- **Its contract grants `Bash`.** A judgment batch would share the
  state of commands run, which a reading batch doesn't. The harness
  allows only `Read`, `Glob` and `Grep`, so it doesn't test that today.
- **Candidates are grouped by name, not by referent.** The names cited
  most are common words (`identity`, `home`, `exited`, `services`). In
  one recorded call, the cited `project_directory` was a config
  variable, but the declaration the check matched was an unrelated test
  helper. A batch built around one name invites the agent to settle what
  the name refers to once for every candidate, and the contract exists
  to stop exactly that. Golden fixtures would need one name with
  different referents as well as one subject with opposite verdicts.

The saving is small next to that cost:

- **Little use.** The only `claims:judgment-agent` calls found on record
  were 65, all in one consuming project on 2 November 2026. This
  repository raises no candidate against `main`.
- **Most of a call's tokens are its starting context.** A call started
  at about 31k tokens (median) and ended at about 38k to 40k. A batch
  would mostly save that start, not repeated reads of a shared subject,
  and much of the start is probably cached. That wasn't priced.
- **Some reading already left the agents.** #274 had the session itself
  settle a claim left `not checked` because it needs a command, history
  or an issue.

**What would reopen it:** a consuming project raising enough judgment
candidates that their per-call cost matters, and a judgment harness
brought up to the reading agent's standard first. That means isolation,
every problem reported, repeats, and fixtures that cover a shared name
with different referents.

## Prior requests

- #277: "Decide whether the judgment agent reads a batch of candidates that share subjects"
