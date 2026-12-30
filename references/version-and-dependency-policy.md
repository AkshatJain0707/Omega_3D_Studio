# Version and Dependency Governance

## Pinning
Pin major/minor/patch versions for production-critical dependencies. Record exact package lockfiles, Blender build hash where practical, browser version, GPU driver, FFmpeg build and Python package versions.

## Compatibility matrix
For every backend, record supported OS, GPU/API, browser, required extension, known limitation, fallback and smoke-test result. Do not infer support from marketing pages or a single device.

## Upgrade process
1. Create an upgrade branch.
2. Read official release notes and migration guides.
3. Update one major dependency group at a time.
4. Run unit, integration, smoke and visual regression tests.
5. Compare representative frames and performance.
6. Update source register and version matrix.
7. Merge only after known breaking changes are resolved.

## Deprecation
Mark deprecated APIs, identify replacement, record removal version and maintain a migration issue. Do not combine code from incompatible releases in one template.

## Supply chain
Use lockfiles, integrity hashes and trusted registries. Review transitive dependencies and licences. Avoid unpinned remote scripts in final deliverables.
