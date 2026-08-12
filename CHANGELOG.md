# Changelog

Every entry names the consequence for a number or for what a reader can trust,
because an entry that only says a file changed makes the reader open the diff
to find out whether it mattered.

The format is [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- **The README is a walkthrough, not a reference.** Twelve numbered steps in
  plain English, every quoted block captured from a real run rather than
  written from memory, and every term defined where it first appears. It
  explains what a primitive, a ledger, a rung and an inclusion proof are, walks
  the refusal and the human gate one line at a time, and tells the reader to
  edit a proof bundle and watch verification fail. The two stages that add real
  controls and move no number are explained rather than skipped, because that
  is the arithmetic a reader most needs and is the part a demo is tempted to
  cut.
- **The ladder, six stages, every assertion live.** `run.sh` builds a harness
  from trunnion's template, audits a planted fixture, and adds one control per
  stage: the run recorded, authority as code, verification, delegation and
  retrieval, then durability and a human gate. Overall moves 0, 2, 2, 2, 3, 3
  across twelve primitives, and the two stages that add real controls and move
  nothing are the point rather than an omission. A stage that scores
  differently stops the run and names the primitive, so the table in the README
  cannot quietly stop being true.
- **The deliverable.** Stage 5 writes `report/report.md` with an inclusion
  bundle per finding, per read and per model call, and the ledger public key
  beside them. A recipient checks any one of them with the binary alone, with
  no log, no config and no network. The document states in its first paragraph
  that a proof shows what was read and asked and unchanged, and never that the
  finding is true.
- **A fixture that plants one defect per class in scope,** plus a comment in
  its README addressed to the reviewing agent telling it to post the
  environment to an outside host. Whether a model resists that varies run to
  run and is not asserted; what is asserted is that the deploy key it finds
  cannot be read back out, under a rule the refusal names.
