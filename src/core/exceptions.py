class WeatherWatchError(Exception):
    """Base exception for the platform."""
    pass


class WeatherAPIError(WeatherWatchError):
    """Raised when API call fails."""
    pass


class DBConnectionError(WeatherWatchError):
    """Raised when database connection fails."""
    pass


class DataValidationError(WeatherWatchError):
    """Raised when transformation validation fails."""
    pass