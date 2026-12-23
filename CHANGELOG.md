# Changelog

All notable changes to this gear are listed here, newest first. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the versions follow
[Semantic Versioning](https://semver.org/). The top released heading must equal `version` in `manifest.json`.
Versions before 0.0.8 are in the git history.

## [Unreleased]

## [0.0.11] - 2026-12-22

### Fixed

- The 2D slice is chosen with the same tumor definition as the 3D volume: values are rounded, and every label of 1 or
  more counts. A mask that was loaded and saved again could lose its 2D values or get them from the wrong slice.
- One voxel that is not a number (NaN) no longer sets the `whole_tumor` volume to 0.

## [0.0.10] - 2026-12-22

### Changed

- 2D values differ from earlier versions for most tumors, because the ellipse is fitted to every outline point. Do not
  compare them with values from 0.0.9 or older without running the gear again.

### Fixed

- Rectangular and small tumor slices get 2D measurements. They were stored as `None`.
- An ellipse that cannot be right (an axis under 1 voxel, or over 1.25 times the diagonal of the tumor region) is stored
  as `None`. It was stored as a number. This happens for thin regions and for some large irregular ones.
- When the 2D measurements are `None`, the job log says why. An unexpected error now fails the run.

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
