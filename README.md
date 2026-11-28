# EGDI paper artifact

Evidence-qualified scientific ingestion: paper-scoped FEDER/ADIL code, pinned
scientific inputs, executable rules, verification programs and reproduction guides.

## Download

Download the [paper artifact release](https://github.com/amarnathgupta2013/EGDI-Paper-Artifact/releases/tag/paper-20261128).
The complete ZIP is 2,560,986,241 bytes and is provided as two numbered parts to
meet GitHub's per-asset limit. Download both parts, `ASSEMBLE.cmd`,
`ASSET_MANIFEST.json` and `SHA256SUMS.txt` into one directory, then run
`ASSEMBLE.cmd` from Command Prompt. It reconstructs and checks the ZIP. Do not
extract the parts individually. The automatically generated GitHub “Source code”
archive is not the scientific data bundle.

## What the complete bundle contains

* The paper-dependent semantic engine and evidence operators in FEDER and ADIL.
* Original scientific files, previous/contextual SQLite indices, ontology/schema
  bindings and attributed clarification snapshots.
* Offline Windows x64 Python, Node.js and SWI-Prolog runtimes and reader libraries.
* Independent ETL/native reference implementations, source audits, tests and
  historical outputs, separated from admissible scientific evidence.
* Per-file hashes, scientific witnesses, proof/validation outputs, and a guide.

The paper's endpoint is an evidence-qualified assessment, before target-record
commitment. No production database or API credential is needed.

## Verification boundary

Fresh M28 interpretation supports the reported formula inputs while leaving
numerical verification open. The independent procedural comparison reproduces
72/72 primary item-state agreements and six stale-evidence policy differences.
The actual ZIP was freshly extracted: all 13,293 manifest-listed files were
authenticated, M28 passed, all 51 pytest cases passed, and four additional
input-isolation probes passed. There are 13,294 ZIP entries because the manifest
itself is an additional entry. Verification receipts are attached to the release.

The paired default-controller replay and current-source ERDA sequence remain
uncertified. `verification_complete: false` in the archive refers to that broader
scientific-replay boundary, not a failed ZIP-integrity test. Do not cite pending
replays as completed fresh reproductions.

Historical ERDA records are preserved as historical provenance. The complete
historical implementation snapshot was not recovered, and the current-source
replay must not be described as exact recovery of its historical counts.

## Reproduce

After downloading and extracting the complete release bundle, read
`ARTIFACT_DESCRIPTION.md` and `REPRODUCTION_GUIDE.md`. Start with `run.cmd verify`,
then `run.cmd m28`, `run.cmd tests`, `run.cmd paired`, `run.cmd erda` and
`run.cmd reference`, each with a fresh writable work directory. Full-controller
replays can take hours; archived outputs are not substitutes for fresh execution.

Third-party notices remain with the bundled distributions. The large data/runtime
archive is a release asset, not part of this repository's Git history.
