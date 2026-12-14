# Release epmt-dash X.Y.Z

Release issue: #

## 1. Prepare the release PR

- [ ] Create or link an issue for the release (`Mint X.Y.Z`).
- [ ] Branch from upstream `main` as `release/X.Y.Z` and set `[project].version`
  in `pyproject.toml` to `X.Y.Z`.
- [ ] Open the version-bump PR against `main`. Confirm package CI (including
  pytest with coverage), Markdown lint, and Pylint pass before merging.

## 2. Tag and publish to PyPI

- [ ] From a clean checkout of the merged release commit, confirm the version
  is `X.Y.Z` and the tag does not already exist. Build the wheel and source
  distribution with `python -m build` into an empty output directory.
- [ ] Check the distributions with `python -m twine check --strict dist/*`
  (assuming the default `dist/` output). Install the wheel in a fresh
  environment, run `epmt_dash gui --help`, and run `python -m pip check`.
- [ ] Confirm an authorized maintainer can publish the `epmt-dash` project
  before pushing the annotated `X.Y.Z` tag to `NOAA-GFDL/epmt-dash`.
- [ ] Confirm the TestPyPI workflow publishes the tagged wheel and source
  distribution before publishing to production PyPI.
- [ ] Upload the checked wheel and source distribution to PyPI. Package CI
  does not publish to production PyPI; use the authorized manual upload process.
  Verify the filenames and version before uploading: PyPI files cannot be
  replaced.
- [ ] Verify `python -m pip install epmt-dash==X.Y.Z` and `epmt_dash gui --help`
  in a fresh environment.

## 3. Publish the GitHub release

- [ ] Create the upstream GitHub release for `X.Y.Z`, generate release notes,
  and attach the source tarball downloaded from PyPI.
- [ ] Verify the published release points to the correct tag and includes the
  notes and PyPI tarball.

Conda-forge packaging is tracked separately in #9.
