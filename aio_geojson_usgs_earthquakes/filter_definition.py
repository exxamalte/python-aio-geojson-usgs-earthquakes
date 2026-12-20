"""USGS filter definitions."""

from __future__ import annotations

from aio_geojson_client.filter_definition import GeoJsonFeedFilterDefinition


class UsgsFeedFilterDefinition(GeoJsonFeedFilterDefinition):
    """Filter definition with a minimum magnitude, in addition to the radius."""

    def __init__(
        self, radius: float | None = None, minimum_magnitude: float | None = None
    ):
        """Initialise filter definition."""
        super().__init__(radius=radius)
        self._minimum_magnitude = minimum_magnitude

    @property
    def minimum_magnitude(self) -> float | None:
        """Return the minimum magnitude."""
        return self._minimum_magnitude

    @minimum_magnitude.setter
    def minimum_magnitude(self, value: float | None):
        """Set the minimum magnitude."""
        self._minimum_magnitude = value
