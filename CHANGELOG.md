---
this_file: CHANGELOG.md
---

# Changelog

All notable changes to the `twat-task` project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [3.0.1] - 2026-12-24

### Documentation

- The code is the same as in the previous version.
- `AGENTS.md` describes the layout, rules, checks and release of this package.
- Finished and outdated entries are gone from the planning files.

## [3.0.0]

### Fixed

- The README example uses a private temporary directory to protect existing files.
- Audio extraction replaces existing files only with `overwrite=True`. A missing input or failed write leaves the destination unchanged. Extraction and the flow reject input aliases.

- `twat task` runs the same CLI as `twat-task` instead of printing the version.
- README and docstrings say that the extraction and transcription tasks are placeholders.

### Changed

- All CLI entry points use the `twat>=3.0.0` launcher. Help runs no command.
  Unknown options, repeated options and one-letter abbreviations such as `-v`
  exit with status 2 before dispatch. Use `--verbose` or `--verbose=false`.
- Audio extraction and cached audio checks use the host's file safeguards.
  Extraction creates missing parent directories and rejects dangling output symlinks.
  With `overwrite=True`, a valid output symlink keeps pointing to the replaced file.
- Python 3.12 or newer is required.
- Workflows load Prefect on demand via `twat-task[prefect]` or `twat-task[all]`. The core CLI works without Prefect.
- The unused `parallel` extra (`twat-mp`) is gone.
- README describes the actual command line.

### Removed

- Tracked agent material: `REVIEW/`, `IMPLEMENTATION_SUMMARY.md`, `HISTORY.md` and
  the unrelated Prefect onboarding script in `examples/`.

## [v1.7.5] - 2025-02-15

### Changed

- Updated README.md with minor improvements
- Project documentation refinements

## [v1.7.3] - 2025-02-15

### Added

- Enhanced task functionality in `task.py`
- New features in main CLI interface

### Fixed

- Improvements to test Prefect integration
- Bug fixes in task execution flow

## [v1.7.0] - 2025-02-13

### Added

- New test Prefect integration file
- Enhanced project configuration

### Changed

- Updated gitignore rules
- Simplified package initialization
- Refined dependency management

## [v1.6.2] - 2025-02-06

### Fixed

- Updated project configuration in pyproject.toml

## [v1.6.1] - 2025-02-06

### Changed

- Refactored task implementation
- Streamlined main CLI interface
- Updated package initialization
- Enhanced test coverage

## [v1.6.0] - 2025-02-06

### Changed

- Significantly simplified README.md
- Focused documentation on core features

## [v1.1.0] - 2025-02-03

### Added

- Comprehensive README with project documentation
- Enhanced project structure
- Initial implementation of pipeline functionality
- Basic CLI interface
- Test framework setup

## [v1.0.0] - 2025-02-06

### Added

- Initial project setup
- GitHub Actions workflows for CI/CD
- Basic project structure
- License and configuration files
- Core package functionality
- Initial test suite

[v1.0.0]: https://github.com/twardoch/twat-task/releases/tag/v1.0.0
[v1.1.0]: https://github.com/twardoch/twat-task/compare/v1.0.0...v1.1.0
[v1.6.0]: https://github.com/twardoch/twat-task/compare/v1.1.0...v1.6.0
[v1.6.1]: https://github.com/twardoch/twat-task/compare/v1.6.0...v1.6.1
[v1.6.2]: https://github.com/twardoch/twat-task/compare/v1.6.1...v1.6.2
[v1.7.0]: https://github.com/twardoch/twat-task/compare/v1.6.2...v1.7.0
[v1.7.3]: https://github.com/twardoch/twat-task/compare/v1.7.0...v1.7.3
[v1.7.5]: https://github.com/twardoch/twat-task/compare/v1.7.3...v1.7.5
