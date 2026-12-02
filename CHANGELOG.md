# Changelog

All notable changes to this plugin are documented here. Format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versions match
`.claude-plugin/plugin.json` and [Semantic Versioning](https://semver.org/)
(a fix is a patch bump; a new check, `claims.toml` key, or doc-author-
facing marker syntax is a minor bump). `claude plugin update` in a
consuming project gates its cache refresh on this version string, not the
git SHA — so this is also the place to check whether an update actually
reached you, not just that one was pushed upstream.

## [Unreleased]

## [0.38.7] - 2026-12-02

- Fixed: in a `true` claim read at one of the finding's trees,
  `check-reading` reads a bare file name such as `retry.py` as the one
  file of that name in the tree, so citing a file only searched there is
  flagged `cited` when it isn't in `read`. Before, the name was dropped,
  and the claim passed on the other files it cited. A bare name several
  files in the tree share is flagged `no-file`, naming it.

## [0.38.6] - 2026-12-02

- Fixed: `check-reading` flags, as `read`, a `read` entry whose own note
  admits only part of the file was read, or that it wasn't opened, such
  as `(first 30 lines)` or `(listed by Glob, not opened)`; the flag quotes
  the note. Before, any note it didn't recognise counted as a full read.
- Fixed: a subject cited by a `true` claim read at one of the finding's
  trees has to be read in full at that tree too, as at the root. Before,
  reading only the cited lines of the tree's copy passed.

## [0.38.5] - 2026-12-01

- Fixed: `check-reading` flags, as `cited`, a `true` claim read at one of
  the finding's trees whose evidence cites no file in that tree. Before,
  a claim could rest wholly on other trees' files, such as the commits
  either side, and be marked as read at a tree nobody opened.
- Changed: the check-claims skill re-sends the findings that need trees
  in reading batches of up to four, no more than one of them a unit of
  more than one claim, rather than one call per finding, as #298's
  golden runs passed. Fewer calls after a first pass with past claims.

## [0.38.4] - 2026-11-30

- Fixed: `check-reading` flags a finding whose unit the reading agent
  split across several objects, each keyed by a line inside it, as
  `matching`, so the finding is re-sent. Before, the extra objects were
  set aside as naming no finding sent, and the one left, holding only
  part of the unit's claims, could be marked as the whole unit.

## [0.38.3] - 2026-11-29

- Changed: the check-claims skill re-sends each finding that needs a past
  or superseded tree to the reading agent alone, rather than batched with
  others that share its subjects. No golden run has yet batched a reading
  that needs trees, so a commit raising several such findings now makes
  one reading-agent call for each on the re-send. The first pass's cap of
  10 is unchanged.

## [0.38.2] - 2026-11-28

- Changed: the check-claims skill's reading batches are capped at 10
  findings, up from 5. Batches of 5 and of 10 both passed the golden runs
  under [ADR 0022](decisions/0022-a-golden-run-rejects-only-what-the-session-cannot-catch.md)'s
  bar, so a commit raising many findings that share subjects costs fewer
  reading-agent calls.

## [0.38.1] - 2026-11-27

- Changed: the check-claims skill's reading batches stay capped at 5
  findings. The cap now waits on golden runs under a new bar,
  [ADR 0022](decisions/0022-a-golden-run-rejects-only-what-the-session-cannot-catch.md)'s,
  where a problem `check-reading` catches before a mark costs a re-send
  rather than rejecting a batch size. Nothing changes in how a session
  reads or marks.

## [0.38.0] - 2026-11-27

- Added: `python3 -m claims.cli check-reading OUTPUT SENT` checks a
  reading agent's output against the findings sent it, and prints each
  finding left with no object or two, a unit or subject not read in full,
  a `true` claim citing a file or lines not in `read` or naming no file,
  and each `not checked` claim. The check-claims skill runs it after every
  reading batch, before marking, in place of comparing these by eye.

## [0.37.8] - 2026-11-27

- Fixed: the reading agent's contract shows its output as an unfenced
  array of one report, where it showed a fenced single object, and ends
  by restating that its final message is the array alone, so it should
  less often wrap its reply in a code fence or prose, or give a bare
  object the session can't read as a reading batch.

## [0.37.7] - 2026-11-26

- Changed: the reading agent gives every path in its report from the
  project root, never as a bare file name, so a `true` verdict's evidence
  always names a file the session can open. It also runs at medium
  effort, the effort its golden runs are made at, whatever the calling
  session's own, unless `CLAUDE_CODE_EFFORT_LEVEL` sets another.

## [0.37.6] - 2026-11-26

- Changed: the skill hands the reading agent up to 5 findings that share
  subjects in one call, where it handed it one, so marking a commit's
  findings takes fewer calls. In the golden runs a finding cost about a
  third of its tokens alone.

## [0.37.5] - 2026-11-25

- Changed: the skill says a larger reading batch has to pass the bar on
  the reading-agent page, in at least 60 golden runs, before its cap goes
  up. The bar weighs a failure by what it would do to a mark. The cap is
  still one finding.

## [0.37.4] - 2026-11-25

- Fixed: the skill no longer lets a mark rest on a `true` verdict whose
  evidence nobody opened. Before marking, the session compares each
  claim's evidence with what the reading agent lists as read, and
  settles what it didn't open. Expect more marks whose `by` names
  the session beside the agent, and more notable readings.

## [0.37.3] - 2026-11-24

- Changed: the skill says what a larger reading batch has to pass before
  its cap goes up: no failed run in 20 golden runs at that size. The cap
  is still one finding.

## [0.37.2] - 2026-11-24

- Fixed: a code span opened by two or more backticks is read as one
  span. `check-links` no longer gates on link syntax inside one, and
  `claim-words` and `temporal-words` no longer read the text after one
  as a single long sentence, or the code inside it as prose.
- Changed: a checked mark on a sentence that now splits differently is
  reported as orphaned: read the new sentences and mark them, and remove
  the old mark with `mark-checked --prune`.

## [0.37.1] - 2026-11-24

- Fixed: a commit that changes the file a symlink points to now raises
  the marked finding that names the symlink in that commit's own run,
  not only in the branch's. A symlink pointing out of the repository is
  still never read.

## [0.37.0] - 2026-11-24

- Changed: after marking, the check-claims skill lists notable
  readings, a claim found false or unchecked, read at an old tree, or
  corrected by the session, before routine ones, and puts that list in
  the pull request, for you to look at first when approving. Marks still
  name `claims:reading-agent (<model>)` and are still `--pending`.
- Changed: a claim the reading agent leaves `not checked` because it
  needs a command, the history or an issue is now settled by the session
  itself, so fewer findings end with a partial mark; one that does says
  why nothing could settle it.
- Changed: the reading agent takes a list of findings and returns one
  report per finding. The skill still hands it one finding per call:
  reading several findings in one call isn't yet reliable enough to
  mark from (`docs/reading-agent.md#reading-batches`).

## [0.36.0] - 2026-11-23

- Changed: in a `[check-links] historical` or `[check-file-refs]
  historical` file, a reference that held where its line was written, or
  whose line predates your adoption of `claims`, is now an advisory
  finding (`check-links-historical`, `check-file-refs-historical`)
  rather than a pass, so you can read it and mark it. Expect a one-time
  batch for references that have moved; a past one takes a past mark
  once (`docs/checks/check-file-refs.md#configuration`).
- Changed: `restatement` and `judgment-agent` read only the lines a diff
  adds in every `[subjects] append_only` file, `CHANGELOG.md` built in,
  and no longer take a `historical` key: one left in either table makes
  `claims.toml` invalid. Move its list to `[subjects] append_only`
  (`docs/configuring.md#append-only-files`).

## [0.35.0] - 2026-11-23

- Added: a `claims` command, so `uvx --from
  git+https://github.com/or1can/claims@<tag> claims …` runs the command
  line from any directory, and `uv run claims …` from a checkout, the same
  as `python3 -m claims.cli` (`docs/installation.md#the-command-line`).

## [0.34.0] - 2026-11-23

- Added: the reading agent infers each claim's kind, intended, current,
  superseded or past, cites what the kind rests on, and reads a past or
  superseded claim at its own tree rather than reporting it `not
  checked`. The `check-claims` skill passes the unit's kind to
  `mark-checked --kind` and each claim's kind in the note
  (`docs/reading-agent.md#kinds-and-trees`).
- Added: `claim-trees --kind past|superseded FILE:LINE` prints the
  commits a past or superseded claim is read at, and `tree-at REV` the
  root of a read-only copy of a commit's tracked files with no `.git`,
  made once per commit under `.claims/trees/`, which ignores itself, so
  it needs no `.gitignore` entry.

## [0.33.1] - 2026-11-23

- Fixed: a commit that changes a file a marked `claim-words`,
  `temporal-words` or `judgment-agent` finding names now shows that
  finding in its own hook run, where before only the branch's run did,
  so the commit that expired the mark can mark it again. A mark that had
  already expired before the range is not raised again
  (`docs/checked-marks.md#when-a-mark-stops-applying`).

## [0.33.0] - 2026-11-23

- Added: `mark-checked --kind intended|superseded|past` records the kind
  of claim a batch of marks holds, with `--evidence PATH[#ANCHOR]` for
  the Status or record a superseded or past kind rests on. A superseded
  or past mark expires when its unit's whole text or its evidence
  changes, not when a subject does, so a mark on a past state stops
  coming back on every edit to a file it names. A mark with no `kind`
  is current and behaves as before (`docs/checked-marks.md#kinds`).
- Changed: `pending-marks`, `approve-marks` and the `fold-approvals`
  preview end each mark with its kind in brackets, `[current]` included,
  and flag a superseded or past mark whose evidence was added or changed
  in the range under review. `pending-marks --base BASE` and
  `approve-marks --base BASE` name where that range starts, such as a
  pull request's base.

## [0.32.0] - 2026-11-20

- Changed: `approve-marks --by NAME` and `fold-approvals --by NAME` now
  write `approved_by = "NAME"` on each entry they approve and leave its
  `by` alone, so the reader stays on record after approval. Entries an
  earlier version approved keep the approver in `by`; nothing migrates
  them. `pending-marks` and the `fold-approvals` preview print each
  mark's `by` beside it (`docs/checked-marks.md`).
- Added: the `claims:reading-agent` subagent reads one markable finding
  in full against its subjects and reports a verdict per claim, and the
  `check-claims` skill now hands each markable finding to it before
  marking, recording `by = "claims:reading-agent (<model>)"`
  (`docs/reading-agent.md`).
- Fixed: `fold-approvals` no longer imports a `claims` package at your
  repository's root in place of its own, which made the fold fail in a
  project holding one.

## [0.31.0] - 2026-11-19

- Added: `fold-approvals BASE --by NAME [--approve REV ...] [--apply]`
  approves pending marks inside the commits that wrote them, each
  against its own commit's tree, by one rebase that also folds in
  `fixup!` commits. It previews unless given `--apply`, puts the branch
  back if the result differs from the old tip by more than approvals,
  and never pushes (`docs/checked-marks.md`).
- Added: `pending-marks --at REV --own` lists only the pending marks
  `REV` wrote itself, not those it inherited unchanged.

## [0.30.1] - 2026-11-19

- Fixed: a `claims.checked.toml` holding two entries with the same
  `file`, `mode` and `unit`, as a merge conflict resolved by keeping both
  sides leaves, is now invalid, naming the second entry's line. It used
  to load, and `approve-marks` then reported approving both while
  leaving one pending (`docs/checked-marks.md`).

## [0.30.0] - 2026-11-19

- Added: `approve-marks REV --by NAME` writes `NAME` as the `by` of each
  entry it approves, replacing any `by` it had, so an approval folded
  into the commit holding the marks can name its approver in the entry
  rather than in a commit-message line. Which entries it approves is
  unchanged, and without `--by` it behaves as before
  (`docs/checked-marks.md`).

## [0.29.3] - 2026-11-18

- Fixed: rewording a line that holds a marked `restatement-ngram`
  survivor, while keeping the quoted words, is now reported by the
  commit hook on the reworded line, as well as orphaning the old mark.
  It used to raise nothing until the branch run in CI, too late to mark
  in the commit that made it (`docs/checks/restatement.md`).

## [0.29.2] - 2026-11-18

- Fixed: `stale-claims` in the commit hook, and in `mark-checked`'s
  default run, now counts the commit you are about to make. A section
  whose subject's only change since the section was written is that
  commit used to score zero, then show up unmarked once the commit
  landed. It is now reported before you commit, with the score the
  commit will give it, so you can mark it in that same commit
  (`docs/checks/stale-claims.md`).

## [0.29.1] - 2026-11-18

- Changed: an approval holds for a mark's content, not for the commit
  you read it at. A rebase, amend or squash that leaves an approved
  entry unchanged no longer needs re-approval, and the approval may be
  folded into the commit that holds the marks instead of being a commit
  of its own (`docs/checked-marks.md`, "Pending marks").
- Changed: the plugin skill now tells an agent to mark the findings its
  own pre-commit run shows in that same commit, not in a separate marks
  commit at the end of a branch.

## [0.29.0] - 2026-11-17

- Added: a checked mark can be pending a person's review.
  `mark-checked --pending` writes `review = "pending"` on each mark; the
  mark quiets its finding as any other does, and the summary line counts
  them as `, M of them pending`. `pending-marks [--at REV]` lists pending
  marks and exits 1 while any exist, for a CI step, and `approve-marks
  REV` approves those unchanged since the commit a reviewer read. A
  script that reads `pending review by` out of `by` can move to these.
- Changed: the plugin skill now tells an agent to mark with `--pending`
  unless you say the reading is yours.

## [0.28.5] - 2026-11-16

- Fixed: a checked mark on an append-only file, such as `CHANGELOG.md`,
  recorded before a rebase or amend rewrote the commit it was read
  against now expires in your clone, as it already did in CI, so you
  see the finding before you push rather than when CI fails.

## [0.28.4] - 2026-11-16

- Changed: `mark-checked` now writes `claims.checked.toml` with its
  entries sorted by file, mode and unit, so two branches that mark
  findings in different files no longer conflict when merged or rebased,
  unless their new entries land next to each other.
  A comment directly above an entry moves with it.
- The first `mark-checked` after upgrading reorders the whole file. Land
  any in-flight branches that touch `claims.checked.toml` first, or
  expect one conflict while they catch up.

## [0.28.3] - 2026-11-11

- Fixed: a change that only adds lines to an append-only file, such as
  `CHANGELOG.md`, no longer makes `stale-claims` report the sections
  that name it. A change that edits, removes or renames a line there
  still does, as does a change to any other file the section names.

## [0.28.2] - 2026-11-10

- Fixed: a heading-shaped line inside a fenced code block, such as a `#`
  comment in a shell or YAML example, no longer starts a `stale-claims`
  section or a checked-mark unit. The lines below it stay in the section
  the fence sits in, so that section is ranked on what they name too.
- A `stale-claims` mark recorded on such a line is now an orphan, and
  fails a `--fail-on-unmarked` run until `mark-checked --prune` removes
  it. Marks on the section around it may expire, since its subjects now
  include what the fence's later lines name.

## [0.28.1] - 2026-11-09

- Fixed: a key `[hook]` doesn't take, such as `enable = false` for
  `enabled`, is now a gate finding under the mode `config`, as an
  unknown `[subjects]` key already was. The CLI and skill report it even
  while the hook is switched off.

## [0.28.0] - 2026-11-09

- Added: `[hook] fail_on_unmarked = ["claim-words", ...]` makes the
  commit hook block on an unmarked advisory finding from a listed check,
  and on an orphaned mark only when its own check is listed. The hook
  still fails open on an internal error and still honours `[hook]
  enabled` and each check's own `enabled`.

## [0.27.0] - 2026-11-09

- Added: `mark-checked --partial` records that a `stale-claims` section
  or `spliced-docs` doc comment was only partly read. A partial mark
  keeps its finding quiet like a full one, and the summary line, CLI and
  commit hook alike, counts it apart: `12 quiet while checked, 4 of them
  partly`. A partial entry can't replace a current full mark. Existing
  marks are unchanged and count as full.

## [0.26.0] - 2026-11-09

- Added: `mark-checked --prune` removes every orphaned checked mark (the
  ones reported as `checked-mark`) from `claims.checked.toml`, in the same
  write as any new marks, so a reworded sentence's old mark goes and its
  new one is recorded in one call. With `--prune`, entries are optional.
- Fixed: replacing or pruning a mark no longer deletes a comment written
  above the entry after it.

## [0.25.0] - 2026-11-09

- Added: `[stale-claims] exclude_sections = ["<path glob>#<slug>"]`
  stops one kind of section being ranked, such as an ADR's
  `decisions/*.md#context`, along with the headings nested under it. A
  skipped section still counts as a subject when another section links
  to it. An entry with no slug, or one no heading could have (`#Context`
  rather than `#context`), is invalid configuration.

## [0.24.0] - 2026-11-03

- Added: `[subjects] navigation = [globs]` lists pages linked for
  navigation. Named without an anchor, a listed page is no longer a
  subject: editing it expires no checked mark and doesn't rank the
  sections linking it in `stale-claims`. An anchored link into it still
  counts that section. Existing marks need no rewrite.

## [0.23.1] - 2026-11-03

- Fixed: a lone carriage return (`\r`) in a file no longer shifts later
  findings onto the wrong line, hides a finding on a line the diff added,
  or makes `historical` treat an added line as shipped. CRLF files read
  as before.
- Changed: a checked mark on a claim that a lone `\r` used to split
  across two lines no longer matches it, and expires once until it is
  marked again.

## [0.23.0] - 2026-11-03

- Added: `python3 -m claims.cli --fail-on-unmarked[=check,...]` exits `3`
  when an advisory finding from a markable check has no checked mark
  keeping it quiet, or a mark is orphaned, so a CI run can require each
  finding be fixed or marked. A gate finding still exits `1`. No
  `claims.toml` key sets it and the commit hook never applies it.
- Added: the CLI's summary line ends `, N mark(s) added in range` when
  the range added entries to `claims.checked.toml`.

## [0.22.0] - 2026-11-03

- Added: a `[subjects]` table in `claims.toml`, whose `append_only` glob
  list names files that only grow. `CHANGELOG.md` is append-only built
  in. An append to such a file no longer counts as `stale-claims` churn
  for a section naming it, and no longer expires a checked mark on a
  claim naming it; changing or removing a line still does both.
- Changed: a new checked mark on an append-only file records its git
  blob id rather than a content hash. A mark written before this keeps
  expiring on any change to the file until it is marked again.

## [0.21.1] - 2026-11-02

- Fixed: every check numbers a file's lines by `\n` alone, as `git diff`
  and `git blame` do. A form feed, vertical tab, `\x1c`–`\x1e`, `\x85`,
  U+2028 or U+2029 in a file no longer shifts later findings onto the
  wrong line, nor makes `historical` treat an added line as shipped or
  the reverse.

## [0.21.0] - 2026-11-02

- Added: `restatement` and `judgment-agent` accept a `historical` glob
  list in `claims.toml`. A shipped entry in a listed changelog, any line
  the diff did not add, is no longer a `restatement` survivor or a
  `judgment-agent` candidate. Unlike `exclude`, the `[Unreleased]`
  section the diff edits is still checked.

## [0.20.4] - 2026-11-02

- Fixed: a Rust `impl` now declares the type it implements, never the
  trait, in `judgment-agent` and `spliced-docs`: `impl PartialEq<str> for
  Text` declares `Text`, so a new trait impl no longer makes every
  citation of the trait's name a `judgment-agent` candidate.
- Fixed: `judgment-agent` no longer takes a method in an `impl … for …`
  block as a subject, since it implements a name the trait declares.

## [0.20.3] - 2026-11-02

- Fixed: `judgment-agent` no longer takes a declaration in test code as a
  subject. Rust `*_tests.rs` files, files under `tests/` and
  `#[cfg(test)]` modules, and Swift `*Tests.swift` files and files under
  `Tests/`, are left out, so a new test helper no longer makes every
  citation of its name a candidate.

## [0.20.2] - 2026-11-02

- Fixed: `judgment-agent` no longer reports a Rust name as added by the
  diff when the earlier tree already had it as a struct field or enum
  variant, so a new `fn` sharing a field's name no longer makes every
  citation of that name a candidate.

## [0.20.1] - 2026-11-02

- Changed: an agent running the `check-claims` skill that cannot start a
  subagent, such as one inside a workflow, no longer judges
  `judgment-agent` candidates itself. It lists them, citation and message
  verbatim, under a heading saying they are not judged, for the session
  that invoked it to dispatch `claims:judgment-agent` on each.

## [0.20.0] - 2026-11-02

- Added: checked marks. `python3 -m claims.cli mark-checked` records, in
  a committed `claims.checked.toml`, that advisory findings were read,
  one note per finding. A marked finding is no longer printed until its
  sentence's wording, or the content of a file it names, changes; the
  summary line counts it as `quiet while checked`. A mark whose sentence
  is gone is reported, and an invalid `claims.checked.toml` blocks a
  commit. See [Checked marks](docs/checked-marks.md).
- Fixed: `claim-words`, `temporal-words` and `restatement` now read a
  changed file whose path holds a space. Such a file was skipped, as if
  the diff had not touched it.

## [0.19.4] - 2026-11-02

- Fixed: `spliced-docs` no longer reports an item declared inside a Rust
  function as undocumented when a `{` sits in that function's signature,
  as in `-> [u8; { N }]` or `-> Foo<{ N + 1 }>`. A const block after a
  comma, `Foo<A, { N }>`, is still read as the body. See [spliced-docs](docs/checks/spliced-docs.md#what-it-checks).

## [0.19.3] - 2026-11-02

- Fixed: `spliced-docs` no longer reports a Rust item as undocumented
  when a `/* */` block comment sits between it and its `///` doc
  comment, or when it is documented with a `/** */` block doc. A
  `/** */` doc is not searched for breaks. See [spliced-docs](docs/checks/spliced-docs.md#what-it-checks).

## [0.19.2] - 2026-11-02

- Fixed: `spliced-docs` no longer reports a Rust item as undocumented
  when only plain `//` comments or blank lines sit between it and its
  `///` doc comment, and never counts an item declared inside a function
  body as undocumented. See [spliced-docs](docs/checks/spliced-docs.md#what-it-checks).

## [0.19.1] - 2026-11-02

- Fixed: `claim-words` and `temporal-words` no longer report a sentence
  an edit only rewrapped. Changing one word of a wrapped paragraph used
  to report every unchanged sentence on the lines it reflowed; now a
  sentence is skipped only when it is, word for word, a whole sentence
  the edit removed from the same file. See [claim-words](docs/checks/claim-words.md#what-it-checks)
  and [temporal-words](docs/checks/temporal-words.md#what-it-checks).

## [0.19.0] - 2026-11-02

- Changed: findings that cite the same line with the same message and
  severity print as one line, every mode that reported them listed in
  its parentheses, in both the CLI and the commit hook. A sentence three
  `claim-words` modes match prints once instead of three times. The
  summary line still counts every finding.
- Changed: `claim-words` and `temporal-words` messages no longer start
  with their own `[mode]` prefix, which repeated the mode the line
  already names. See [The command line](docs/installation.md#the-command-line).

## [0.18.1] - 2026-11-01

- Fixed: `claim-words-counts` no longer reports a pronoun "one" ("one
  that fails"), a digit in a version number ("0.16 it", "v0.11.0") or a
  digit after a label or `#` ("rule 3", "exit 2", "#12"). No
  `claim-words` mode reads inside an inline code span or a link's
  destination any more. See [claim-words](docs/checks/claim-words.md#what-it-checks).

## [0.18.0] - 2026-11-01

- Changed: `stale-claims` ranks only the sections that name a file the
  diff range changed, so a commit no longer prints the same whole-tree
  ranking whatever it touched. To see every section, run the command line
  over a wide range. See [auditing the whole tree](docs/checks/stale-claims.md#auditing-the-whole-tree).

## [0.17.6] - 2026-11-01

- Fixed: `claim-words` and `temporal-words` no longer report a file's
  untouched last line when it had no trailing newline and the diff
  appends text after it, or when a diff only drops that newline.

## [0.17.5] - 2026-11-01

- Fixed: `claim-words` and `temporal-words` no longer end a sentence at
  `e.g.`, `i.e.`, `vs.`, `etc.` or `cf.`, before a lowercase word, or
  inside square brackets (a link's text) or an inline code span, so a
  finding quotes the whole sentence rather than half of it. See
  [claim-words](docs/checks/claim-words.md#what-it-checks).

## [0.17.4] - 2026-11-01

- Fixed: a check's own `enabled` in `claims.toml` must now be `true` or
  `false`. Anything else, such as `enabled = "false"` (which left the
  check on) or `enabled = 0` (which silenced it), blocks every commit as
  an invalid `claims.toml` until it is fixed. See [silencing one check at
  commit time](docs/configuring.md#silencing-one-check-at-commit-time).

## [0.17.3] - 2026-10-31

- Fixed: `restatement` never reports a line the diff itself added. Moving
  a sentence from one file into another no longer reports the new copy
  as a survivor of its own removal, and a moved copy no longer counts
  toward `duplication_threshold`. See [what it checks](docs/checks/restatement.md#what-it-checks).

## [0.17.2] - 2026-10-31

- Fixed: `restatement` reads only the comments in a `.py`, `.sh`, `.rs`
  or `.swift` file (docstrings too, in Python), so deleting a line of
  code no longer reports an identical line of code elsewhere as a
  retracted claim. A project with `.rs` in `extensions` will see far
  fewer findings. See [what it checks](docs/checks/restatement.md#what-it-checks).

## [0.17.1] - 2026-10-31

- Fixed: `claim-words` and `temporal-words` read each row of a Markdown
  table as its own sentence. Before, the whole table was one sentence, so
  editing one cell reported every row, under every mode any row matched.

## [0.17.0] - 2026-10-28

- Added: `[nudge] enabled = false` in a clone's git-ignored
  `claims.local.toml` silences the plugin's reminder that no git hook runs
  `claims` there, for that clone only. The commit gate never reads it; see
  [Silencing the reminder in one clone](docs/configuring.md#silencing-the-reminder-in-one-clone).

## [0.16.4] - 2026-10-28

- Fixed: a `claims.toml` whose `hook` is not a table, such as `hook =
  false`, or whose `[hook] enabled` is not `true` or `false`, such as
  `"false"` or `0`, now blocks the commit as invalid, naming `[hook]`.
  Before, the first let the commit through unchecked, and `enabled =
  "false"` left the gate on.

## [0.16.3] - 2026-10-28

- Fixed: `spliced-docs` no longer treats a documented Rust or Swift item
  as undocumented when an attribute spanning several lines, such as a
  wrapped `#[serde(...)]` or `@available(...)`, sits between its doc
  comment and the item.

## [0.16.2] - 2026-10-28

- Changed: when the commit gate is not active, the agent is now also asked
  to tell you, with the installation link, so you hear it in hosts such as
  Zed that don't show the hook's own message. In a terminal you may see
  it twice.

## [0.16.1] - 2026-10-28

- Fixed: through pre-commit, the `claims` hook shows its advisory findings
  on a commit it lets through. pre-commit hid them, since it only shows a
  passing hook's output when the hook is verbose. Move `rev:` to
  `v0.16.1` to get it.

## [0.16.0] - 2026-10-28

- Changed: the commit gate now needs a git `pre-commit` hook installed in
  your repository; the plugin no longer gates commits itself. See [The git
  `pre-commit` hook](docs/installation.md#the-git-pre-commit-hook). Commits made by hand or in
  CI are gated too, and `git -C` or `cd` before a commit no longer slips
  past.
- Added: in a repository with a `claims.toml` but no hook that runs
  `claims`, a Claude Code session says at start, and at the next prompt
  after a `cd` into it, that the gate is not active.

## [0.15.0] - 2026-10-27

- Added: `claims` runs as a git `pre-commit` hook, so a commit made
  outside Claude Code is gated too. Use the `claims` hook id from
  pre-commit.com, or run `claims-pre-commit` through `uvx` from lefthook,
  husky or a plain `.git/hooks/pre-commit`; see `docs/installation.md`.
  It makes the same decision as the plugin's hook, which is unchanged.
- Added: releases are tagged `v<version>`, for a hook's `rev:` or `@<tag>`
  to pin.

## [0.14.1] - 2026-10-27

- Fixed: a commit with only advisory findings no longer skips Claude
  Code's permission prompt. The hook attaches the findings as context and
  leaves the decision to your own permission rules, where it used to
  answer `allow`.

## [0.14.0] - 2026-10-27

- Changed: the commit hook runs only in a repository with a `claims.toml`
  at its root, so a project without one must add one, an empty file is
  enough, to keep its commits gated. The CLI and the `check-claims` skill
  still run anywhere on defaults.
- Fixed: a commit is decided in the repository it targets. A session in a
  subdirectory reads the root `claims.toml` and checks the whole repository,
  and `git -C <path> commit` is decided in `<path>`'s repository.

## [0.13.6] - 2026-10-27

- Fixed: `claim-words` no longer reads sentences inside a fenced code
  block. Captured output or an example in a designated file was reported
  like prose, with findings no rewording could clear. `temporal-words`
  and the other prose checks already skipped fenced blocks.

## [0.13.5] - 2026-09-28

- Fixed: in a `historical` file, a line recording a removal no longer
  gates in the commit that makes the removal. `check-links` and
  `check-file-refs` now also accept a reference that held in the tree
  just before the line was written — the blamed commit's parent, or
  `HEAD` for a line not yet committed — and a finding says so: `(not in
  the working tree, nor at abc1234 where this line was written or just
  before it)`, or `(... nor at HEAD)`.

## [0.13.4] - 2026-09-28

- Changed: `stale-claims` scores a link to a heading, `page.md#anchor`
  (or the same path and anchor bare in prose), against the commits that
  touched that section only, not the whole page. A page linking one
  heading of a busy page no longer ranks as stale because some other
  part of it changed; the finding names the subject as `page.md#anchor`.

## [0.13.3] - 2026-09-28

- Changed: internal only — `check-file-refs` and `stale-claims` now share
  their path parsing through a public module instead of one check
  importing the other's private helpers. No finding changes.

## [0.13.2] - 2026-09-27

- Fixed: in `stale-claims`, a backticked name with an extension now names
  a file only when the extension matches that file's own, letter case
  included. Before, `` `hook.json` `` resolved to `hook.py` whenever that
  was the only file with the stem `hook`, and did so even in a file
  outside `module_reference_scope`. Expect fewer sections ranked where
  prose cites a config or data file whose stem a source file shares.

## [0.13.1] - 2026-09-27

- Fixed: `stale-claims` now counts a path starting with `.`, such as
  `.github/workflows/ci.yml`, as a subject. Before, it never matched.
- Fixed: `stale-claims` no longer matches a path starting with `~/` or
  `/` to a file in the repository. A path that does not resolve from the
  repository root is now tried from the citing file's directory, and a
  path starting with `../` is read from there only. Expect more sections
  ranked, from relative links between pages.

## [0.13.0] - 2026-09-26

- Changed: `check-links` now checks every relative link, not only links
  to `.md` pages. A broken link to a source file, an image or a directory
  is a gate finding. An anchor on a non-Markdown target (`app.py#L10`) is
  ignored, and a directory passes when git tracks a file under it.
- Changed: a link target must now be tracked by git, including a `.md`
  page, so a link to an untracked or git-ignored file now gates. If you
  link to a file you keep out of git on purpose, list it under the new
  `[check-links] known_untracked` key.
- Changed: `check-links` no longer reads links inside fenced code blocks
  or inline code spans.

## [0.12.9] - 2026-09-26

- Fixed: `check-file-refs`' `known_untracked` now also exempts an
  untracked file cited relative to the citing page's own directory. The
  glob is matched against that file's path from the repository root, and
  the file must still exist inside the repository.

## [0.12.8] - 2026-09-26

- Fixed: `check-links` no longer reports a link whose destination starts
  with `~` or `/` as a broken link. Such a link is now skipped, as
  `check-file-refs` already skips the same shape.
- Changed: a GitHub-style repo-root link (`/docs/page.md`) is therefore
  no longer checked by `check-links` either. Write it relative to the page
  to keep it gated.

## [0.12.7] - 2026-09-26

- Fixed: `stale-claims` no longer treats your root `claims.toml` as the
  subject of a section. Since 0.12.6, a backticked `claims` (the tool's
  name) or `claims.toml` could resolve to it, so edits to your own
  configuration flagged most prose that mentions the tool.

## [0.12.6] - 2026-09-26

- Fixed: in `stale-claims`, a bare backticked name no longer resolves to
  a file matching `[stale-claims] exclude`. A file named by explicit path
  is still a subject even when excluded. A stem an excluded file shared
  with one other file now names that other file, so a project whose
  excluded files shared stems with its own may see new findings.

## [0.12.5] - 2026-09-26

- Fixed: a `claims.local.toml` table that names no registered check, such
  as `[executable_claims]` for `[executable-claims]`, is now a gate
  finding against that file, with the same suggestion `claims.toml` gets.
  It previously granted nothing and reported nothing. `[hook]` there is
  reported too, since the hook's switch is read from `claims.toml` only.

## [0.12.4] - 2026-09-25

- Fixed: the commit hook now gates a `git commit` run through a git alias
  (`git ci` with `alias.ci = commit`, or a `!` shell alias that commits),
  inside `bash -c`, `sh -c` or `zsh -c`, or through `eval`. Each of these
  previously let the commit land with every check skipped. A shell called
  by path (`/bin/zsh -c`) is still not gated.
- Changed: the hook now also starts for any Bash command that runs
  `bash`, `sh`, `zsh` or `eval`, so that it can look inside them. It
  returns straight away when no commit is found.

## [0.12.3] - 2026-09-25

- Fixed: `claim-words`' `files` globs now match case-sensitively on every
  platform, like every other check's globs. On Windows they previously
  ignored case, so a `docs/*.md` glob also designated the pages of a
  capitalised `Docs` directory.

## [0.12.2] - 2026-09-25

- Fixed: `check-config-defaults` no longer reads lines inside a fenced
  code block. A page showing the claim syntax as an example, such as
  `` `TIMEOUT` defaults to `30` `` inside a fence, was previously checked
  as a real claim. `check-env-vars`, `check-file-refs` and
  `check-cli-flags` already skip fenced blocks the same way.

## [0.12.1] - 2026-09-25

- Fixed: the skill's on-demand `claims.toml` review now checks the
  `historical` globs of `check-links` and `check-file-refs`. A
  `historical` entry that matches no tracked file was previously never
  reported, so a mistyped one went on resolving every mention against the
  working tree without anything saying so.

## [0.12.0] - 2026-09-25

- Added: `check-file-refs` accepts a `historical` glob list in
  `claims.toml`, the same key `check-links` already takes. A bare path
  mention in a matching file that no longer resolves passes if a file was
  at that path in the commit that wrote its line, so a shipped changelog
  or decision-record entry citing a file by its bare path no longer
  blocks moving that file. Uncommitted lines, and lines a later commit
  touched, are still checked; a finding on a historical line names the
  commit it was also tested at. See `docs/checks/check-file-refs.md`.

## [0.11.1] - 2026-09-25

- Changed: the `claim-words` page no longer recommends designating a
  changelog or decision records. Its `files` row now gives the test —
  would you want this file's claims re-verified against the tree as it
  stands? — and names those two as files that usually fail it; the
  example configuration is `["spec.md", "CONTEXT.md", "AGENTS.md"]`. If
  you followed the old advice, expect most of this check's findings in
  those files to be noise, and consider dropping them.
- Changed: the Concepts page's "record-like" is replaced by live and
  dated claims, under the headings "Live and dated claims" and
  "Designated files".

## [0.11.0] - 2026-09-25

- Added: `temporal-words`, an advisory check that reads the sentences a
  diff added to the pages you designate and reports the ones dated by a
  version number (`0.3.0`, `pre-0.9.0`) or by version-history wording
  (`yet`, `used to`, `currently`, `previously`, and `now` beside a
  backticked citation). A reference page has no version picker, so
  "since 0.21.0" is unusable to a reader and a "yet" goes false the day
  the thing lands. Opt in with `files` under `[temporal-words]`; with no
  section the check reports nothing. Give it the opposite file set from
  `claim-words`: a changelog and release notes are where this wording is
  correct. A match inside a code span or a fenced block is never
  reported, and a blockquote does not exempt a sentence here the way it
  does under `claim-words` — see `docs/checks/temporal-words.md`.

## [0.10.5] - 2026-09-25

- Fixed: the Configuring page and the `check-citations` and
  `judgment-agent` pages no longer say that a table named for either
  check "configures nothing". Both accept `enabled = false` like any
  other check, which takes them out of the commit gate; the two checks
  read no other key.

## [0.10.4] - 2026-09-25

- Changed: the Configuring page and the `check-claims` skill now send
  you to a check's page under `docs/checks/`, which ships in the plugin
  beside `claims/`, for what the check does, every `claims.toml` key it
  reads with its shape and default, and what it misses. A check's module
  docstring under `claims/checks/` no longer carries that account; it
  holds only the reasoning behind the check.

## [0.10.3] - 2026-09-24

- Fixed: `enabled = false` under `[check-config-defaults]` no longer
  crashes the check. It read every key of its section as a setting
  mapping, so the shared per-check switch was reported as a malformed
  target instead of silencing the check at commit time.

## [0.10.2] - 2026-09-24

- Changed: the documentation site gains a Concepts page (gate versus
  advisory, mode, candidate versus verdict, designated and record-like
  files, the retired-quote exemption) and a Configuring `claims` page
  (the hook toggle, per-check `enabled`, the unrecognized-table gate,
  the fixed command blocklist, and the `claims.local.toml` grant
  mechanism). The former in-repo configuration page is gone; a check's
  own `claims.toml` keys are documented in its module docstring under
  `claims/checks/` until each check has a page of its own, and the
  `check-claims` skill now points there too.

## [0.10.1] - 2026-09-23

- Changed: this plugin's own architecture decision records moved from
  `docs/adr/` to `decisions/`, and its agent process docs from
  `docs/agents/` to `agents/`. Nothing a consuming project configures or
  runs changes; the paths only matter if you follow a pointer out of a
  check's own docstring, this changelog, or the README into the repo.

## [0.10.0] - 2026-09-21

- Added: `check-links` accepts a `historical` glob list in `claims.toml`
  for append-only records (a changelog, release notes, ADRs). A link in a
  matching file that no longer resolves in the working tree passes if it
  resolved at the commit that wrote its line, so a page those records
  link to can be renamed or restructured without editing the record or
  leaving stub headings behind. Uncommitted lines are unaffected, and a
  line older than the commit that first added `claims.toml` is never
  flagged. See `decisions/0002-historical-links-resolve-at-their-own-commit.md`.

## [0.9.0] - 2026-09-17

- Added: any check can now be silenced from the automatic commit-time
  gate on its own, via `enabled = false` in that check's own
  `claims.toml` section — alongside the existing plugin-wide `[hook]
  enabled = false`, not instead of it. `python3 -m claims.cli` and the
  `check-claims` skill are unaffected either way; both keep showing that
  check's findings on demand.

## [0.8.0] - 2026-09-17

- Added: `stale-claims` now accepts its own `exclude` glob-list key
  (`claims.toml`), same shape as every sibling check's `exclude` — it was
  the one check missing this, with only the built-in `CHANGELOG.md`
  exclusion and no way for a project to name its own.

## [0.7.0] - 2026-09-17

- Added: `check-file-refs` now accepts an explicit inline annotation
  immediately after a bare path mention — a template placeholder like
  `decisions/NNNN-slug.md`<!-- example --> or a fully hypothetical
  example — to declare it's not a real path, so it stops gating
  identically to a broken reference. See `claims/checks/check_file_refs.py` for the
  exact syntax. An annotation with nothing valid immediately before it is
  itself an advisory finding.

## [0.6.9] - 2026-09-17

- Fixed: `check-file-refs` false-positived on a home-directory reference
  (`~/.docker/config.json`) or a host-absolute path
  (`/etc/docker/daemon.json`) — neither is a repo-relative claim, but the
  leading `~`/`/` was silently dropped before resolution, so both were
  checked against the repo root and reported as broken.
- Added this changelog, so a version bump carries an explanation
  consumers can read without cloning the repo and reading the diff.

## [0.6.8] - 2026-09-16

- Fixed: `check-file-refs` gated a correctly-cited, deliberately
  gitignored file (e.g. `.claude/settings.local.json`) identically to a
  typo. A candidate matching a new `known_untracked` glob list
  (`claims.toml`) is exempted from the git-tracked-set requirement, but
  still has to resolve to a real file confined to the repo.

## [0.6.7] - 2026-09-16

- Fixed: `check-file-refs` only ever resolved a bare path mention against
  the repo root. A candidate that doesn't resolve there is now tried
  again against the citing file's own directory — a per-skill
  `references/*.md` layout, cited from its own sibling doc, no longer
  false-positives.

## [0.6.6] - 2026-09-16

- Fixed: `executable-claims` blocked safe `N>&M` file-descriptor
  duplication (`2>&1`) identically to a real `>&file` write, breaking the
  standard "capture stderr too" idiom most test runners (including
  Python's own `unittest`) need for their real summary line.

## [0.6.5] - 2026-09-16

- Documented the class-sweep step for broadening a search after a
  `judgment-agent` verdict comes back refuted (`claims/skill/SKILL.md`);
  no behavior change.

## [0.6.4] - 2026-09-16

- Added `check-cli-flags` (advisory): flags a claim naming both a script
  and a CLI flag together where `<script> --help` doesn't actually list
  it. Shares `executable-claims`' deny-by-default local-grant mechanism.

## [0.6.3] - 2026-09-16

- Added `check-env-vars` (advisory): flags a backtick-quoted
  `ALL_CAPS_WITH_UNDERSCORES` name that doesn't appear anywhere in a
  configured scope of files (`.env.example` by default).

## [0.6.1] - 2026-09-16

- Added `check-config-defaults` (advisory): flags a claim shaped `` `NAME`
  defaults to `value` `` whose stated value doesn't match the
  project-mapped `file:line` holding that setting's real default.

## [0.6.0] - 2026-09-16

- Added `check-file-refs` (gate): flags a bare, unmarked prose mention of
  a file path that doesn't resolve to a tracked file.

## [0.5.3] - 2026-09-15

- Documented the `judgment-agent` candidate → subagent verdict loop
  (`claims/skill/SKILL.md`); no behavior change.

## [0.5.2] - 2026-09-15

- Added the `check-claims` skill's on-demand, explicit-ask-only review of
  whether a project's own `claims.toml` values are actually doing
  anything (a stale `exclude` glob matching nothing, say).

## [0.5.1] - 2026-09-15

- Fixed: `restatement`'s `extensions` config didn't coerce a bare string
  to a one-element list, unlike every other list-shaped config key.

## [0.5.0] - 2026-09-15

- Added a gate finding for a `claims.toml` top-level table that names
  neither a registered check nor `[hook]` (e.g. a typo'd
  `[executable_claims]`) — previously that section's keys silently
  configured nothing.

## [0.4.0] - 2026-09-15

- Changed: `executable-claims` now denies a marker's command by default,
  requiring an exact-string grant in a git-ignored, per-machine
  `claims.local.toml` before it will run. See
  `decisions/0001-executable-claims-deny-by-default.md`.

## [0.3.0] - 2026-09-14

- Changed: `executable-claims` rejects a marker command piping through
  `sed`/`awk`/`grep` — untestable inline text logic that only ever
  existed as a string in an HTML comment.

## [0.2.6] - 2026-09-14

- Added `stale-claims`' `module_reference_scope` config, scoping which
  files a bare module citation counts as a subject in.

## [0.2.5] - 2026-09-14

- Changed: `spliced-docs`' noisier "unknown" mode is now opt-in via
  `claims.toml`'s `modes` key rather than always running.

## [0.2.4] - 2026-09-14

- Fixed: `restatement` no longer flags text duplicated on purpose across
  more than `duplication_threshold` files (a shared license header, a
  generated banner) every time one copy changes.

## [0.2.3] - 2026-09-14

- Changed: `executable-claims`' timeout is now configurable
  (`claims.toml`'s `timeout` key) and reports advisory, not gate, since a
  timeout means the check never got an answer, not that the claim is
  false.

## [0.2.2] - 2026-09-14

- Added a config-driven `exclude` glob list for `executable-claims` and
  `check-links`.

## [0.2.1] - 2026-09-13

- Fixed: the automatic hook now gates specifically on `git commit`, not
  every `Bash` tool call.

## [0.2.0] - 2026-09-12

- Established this versioning policy (see `AGENTS.md`'s own "Versioning"
  section) after discovering the version had been stuck at `0.1.0` since
  the plugin's initial packaging, silently starving installed copies of
  every fix landed since.

## [0.1.0] - 2026-09-09

- Initial plugin packaging and distribution.
