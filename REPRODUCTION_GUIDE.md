# Reproduction guide

## Preparation

The download is hosted at <https://github.com/amarnathgupta2013/EGDI-Paper-Artifact/releases>.
Use the release assets, not GitHub's automatically generated source-code ZIP.
For a multipart release, download every `EGDI-Paper-Artifact.zip.partNNN`,
`ASSEMBLE.cmd`, `ASSET_MANIFEST.json` and `SHA256SUMS.txt` into one directory.
Open Command Prompt in that directory and run `ASSEMBLE.cmd`. It creates the ZIP,
verifies its SHA-256 checksum and refuses to overwrite an existing archive.
Do not extract individual parts.

Extract the complete ZIP to a short local Windows x64 path (for example, `C:\EGDI`) to avoid Windows path-length restrictions. Do not run from inside the ZIP. Keep its directory structure intact. Use a separate writable work directory with sufficient free space; the work directory must not be inside `FEDER` or `ADIL`. A bundled Python runtime, Node runtime, SWI-Prolog runtime, and reader dependencies are supplied. No API key, PostgreSQL, Neo4j, external service, or paid model call is required.

Run commands from the extracted artifact directory in Command Prompt or PowerShell. In PowerShell use `./run.cmd` in place of `run.cmd`.

```text
run.cmd verify
run.cmd m28 --work D:\egdi-review\formula
run.cmd tests --work D:\egdi-review\tests
run.cmd paired --work D:\egdi-review\paired-study
run.cmd erda --work D:\egdi-review\erda-study
run.cmd reference --work D:\egdi-review\reference-study
```

Alternatively, execute all checks serially in a fresh directory:

```text
run.cmd all --work D:\egdi-review\complete
```

Use a fresh work directory for an independent rerun. The four ERDA workers intentionally share their episode workspace; the fifth uses `independent-fresh`, a separate database, private clarification copy and generated sidecar directory for fresh recomputation. The runner manages this sequence. Do not run several full studies concurrently on a memory-constrained host: paging and external-drive contention can dominate runtime.

## What to inspect

| Command | Recomputed outputs | What it establishes |
|---|---|---|
| `verify` | Manifest check printed to console | Every declared file is present and has its recorded hash; missing input closure is rejected. |
| `m28` | `m28/M28.json`, completion/log/metrics | Fresh original-file extraction, warrant for reported formula inputs, and explicit numerical/baseline limits. |
| `tests` | JUnit XML, logs | Regression checks for reporting accounting, source/formula contracts, and entity-context behavior. These are bounded tests, not a proof of global scientific accuracy. |
| `paired` | Per-arm source/assessment/unified/checkpoint/audit files; comparison and row accounting | Default-controller replay and disposition comparison, preserving unmatched/deferred categories. |
| `erda` | Four generation directories, fresh assessment, workspace and comparison | Stable source cohort, occurrence retirement/reopening, preserved definition obligations, and equality of final dispositions with fresh recomputation. |
| `reference` | Independent worker logs and newly generated `FINDINGS.json` | Bounded procedural agreement and the separately reported stale-evidence policy difference. |

Each worker records its elapsed time and, where available, Windows peak process memory. Process memory excludes child processes and filesystem cache unless explicitly stated. Logs contain tracebacks on failure. A failed command is not a successful reproduction; preserve its work directory for diagnosis.

## Formula walkthrough

Open `exposure 2/exposure_2_data_summary.xlsx`, sheet `Summary`, cell `M28` in the supplied originals. It reports `=L28*(E28-D28)/1000`. The fresh `M28.json` identifies `D28` and `E28` as flat-top start/end times in milliseconds and `L28` as flux in inverse square metres per second. Their labels and units are witnessed by rows 23 and 24 of the original workbook. The operator checks that the duration and exact `1/1000` conversion yield the reported fluence unit, inverse square metres.

Expect `reported_inputs: proved` and `numerical_verification: open`. The upstream chain contains `PI()` and `SIN()`, outside this arithmetic verification profile. Stored workbook results are not accepted as an independent calculation. The warrant does not establish a specimen, a physical occurrence, an acquisition, or write authorization. The subtraction of start and end times also does not create a material-state baseline requirement.

## Accounting

Generated obligation **rows** and grouped comparison keys are different units. The paired report preserves the historical grouping for comparability and supplies disjoint row accounting. Four expression-category aggregates are coarser than source items: their aggregate comparison is not credited as individual expression matching. Old-only groups are not silently treated as refuted or retired. New supported obligations are not reported as independently measured observations or complete mappings.

## ERDA historical boundary

The archived four-generation result and executable current-source replay are explicitly distinct. Inspect `EXPERIMENTS.json`, the newly generated ERDA report, code hashes, and historical records before citing a count. If the current replay does not reproduce the required retirement/reopening and definition-preservation properties, the ERDA gap is unresolved; an archived ledger alone is not a replacement for the failed replay.

Acceptance requires a nonempty, source-derived occurrence cohort, unchanged selected field identities, the same occurrence IDs after repeated withdrawal, exact verified retirement on restoration, preservation of every definition obligation from its introduction, and unchanged definition dispositions. Both withheld generations must agree with the independent fresh recomputation; the restored generation must agree with the initial assessment. These checks compare IDs and dispositions, not only totals. They are empirical checks of this sequence, not a proof for arbitrary evidence revisions.

The bundled `test_artifact_acceptance.py` deliberately corrupts small controlled traces to check that the comparison rejects empty cohorts, changed selections, wrong retirements, changed obligation IDs, dropped definitions, changed definition dispositions and disagreement with fresh recomputation. Those controlled traces test the checker; they do not replace the scientific ERDA runs.

## Optional source inspection

Start with the manifest's file roles, then follow the checkpoint references to the assessment, source selectors, operator identity, rule catalog, grounded proof, and validation result. The original workbook/PDF/image bytes are supplied for independent inspection. No expected-result file is an admissible scientific input. The artifact intentionally has no target writer configured because the paper's evaluated endpoint precedes commitment.

The `preparation` directory records how the author selected dependencies, sealed hashes and assembled the ZIP. These scripts refer to author-side source locations and are supplied for inspection, not as prerequisites for reviewers. Use `run.cmd` to reproduce experiments from the supplied bundle. An explicitly partial-verification release is marked in `MANIFEST.json` and `REPRODUCTION_STATUS.json`; it must not be described as a fully verified release.
