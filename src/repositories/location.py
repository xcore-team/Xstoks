from .base import BaseRepository
from ..models.location import Location

class LocationRepository(BaseRepository[Location]):
    model = Location
