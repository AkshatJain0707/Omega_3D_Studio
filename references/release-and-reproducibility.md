# Release Engineering and Reproducibility

## Release contents
Package manifest, source, assets or asset references, licence file, environment report, logs, render settings, output media, audio masters, QA report, checksums and version notes.

## Reproducible build
Document exact commands, dependency versions, environment variables, seeds, paths and expected outputs. A clean machine or clean project copy should be able to reproduce the result within documented tolerances.

## Checksums
Generate SHA-256 checksums for final media and important source artifacts. Verify checksums after copying or uploading. Do not use file size alone as integrity proof.

## Release states
`DRAFT`, `CANDIDATE`, `RELEASED`, `WITHDRAWN`. A candidate is not a release. A release must pass hard gates and have a named approval record.

## Rollback
Retain prior release package and manifest. If a defect is found, identify affected versions, withdraw or mark superseded, and issue a corrected package with a new version and changelog.
