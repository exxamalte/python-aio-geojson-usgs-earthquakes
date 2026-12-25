# Changes

## Unreleased
* Removed the `pytz` dependency. `datetime.UTC` is used instead.
* Bump aio_geojson_client to 2026.12.0.
* Fixed `update_override` raising an error for any override other than `None`. A dict with a minimum magnitude is applied as before, and a `GeoJsonFeedFilterDefinition` now applies its radius.
* Added `UsgsFeedFilterDefinition`, a filter definition with a minimum magnitude and a radius, for use with `update_override`.
* Fixed the last timestamp calculation failing when some entries have no updated date.
* Type hints: `_extract_from_feed` accepts a `Feature` or `FeatureCollection`, as in the parent library. The `attribution` of an entry can be `None`. mypy passes for the library.
* Added mypy to the CI lint job and to the pre-commit hooks.
* README updated: status codes (`OK_NO_DATA` for HTTP 304, `ERROR` for non-GeoJSON responses), filter overrides with `update_override` and `UsgsFeedFilterDefinition`, and a geometry note.
* README example: the radius is now 500 km, matching its comment (it was `5000`). The deprecated `asyncio.get_event_loop()` call is replaced by `asyncio.run()`.
* Publishing to PyPI now runs the full CI workflow (lint and tests on all supported Python versions) first, and only publishes if it passes. The release tag must also match the version in `pyproject.toml`.
* Tests no longer use the deprecated `loop` argument of `ClientSession`. A coverage gate of 95% is enforced in `.coveragerc`.
* Code quality: fixed `datetime` type annotations, updated the `time` and `updated` annotations to allow `None`, and applied ruff fixes.

## 2026.8.1 (12/08/2026)
* Fixed trusted publishing workflow. 

## 2026.8.0 (12/08/2026)
* Added trusted publishing workflow.

## 2026.6.0 (30/06/2026)
* Added Python 3.13 support.
* Added Python 3.14 support.
* Removed Python 3.9 support.
* Removed Python 3.10 support.
* Bump aio_geojson_client to 2026.6.0
* Bump pytz to 2026.2
* Bump ruff to 0.15.20
* Code quality improvements
* Changing to date-based versioning

## 0.4 (07/10/2024)
* Bump aio_geojson_client to 0.21.
* Removed Python 3.8 support.
* Code quality improvements.

## 0.3 (26/01/2024)
* Bumped version of upstream aio_geojson_client library to 0.20.
* Improved JSON parsing error handling, especially when not using Python's built-in JSON parsing library.
* Code quality improvements.
* Added Python 3.12 support.
* Bumped library versions: black, flake8, isort.
* Migrated to pytest.

## 0.2 (25/01/2023)
* Added Python 3.11 support.
* Removed deprecated asynctest dependency.
* Bumped version of upstream aio_geojson_client library to 0.18.

## 0.1 (18/03/2022)
* Initial release with support for USGS Earthquake Hazards Program feed.
* Calculating distance to home coordinates.
* Support for filtering by distance and minimum magnitude.
* Supporting all the features available in non-async library 
  ([python-geojson-client](https://github.com/exxamalte/python-geojson-client)).
