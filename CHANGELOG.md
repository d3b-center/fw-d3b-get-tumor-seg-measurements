# Changelog

All notable changes to this gear are listed here, newest first. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the versions follow
[Semantic Versioning](https://semver.org/). The top released heading must equal `version` in `manifest.json`.
Versions before 0.0.8 are in the git history.

## [Unreleased]

## [0.0.9] - 2026-12-22

### Changed

- The base image is pinned by digest, and flywheel-sdk moves to 23.0.0. Measurements are the same as in 0.0.8.
- The job log names the session by its ID, not its label.

## [0.0.8] - 2026-12-22

### Changed

- The image runs Python 3.12, and all Python packages have exact versions.

### Fixed

- `cross_sectional_area` is the area of the fitted ellipse. It was 4 times too large.
- A run replaces only the measurements of its own segmentation type. It deleted all other session measurements.
