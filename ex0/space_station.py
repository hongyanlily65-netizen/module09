from pydantic import BaseModel, Field, ValidationError     # type: ignore
# For windows python3 -m venv venv
# source venv/bin/activate
# pip install pydantic
# deactivate (to leave venv)
from typing import Optional
from datetime import datetime


class SpaceStation(BaseModel):
    """
    The Cosmic Data Observatory monitors hundreds of space
    stations across the galaxy.
    Each station reports vital statistics including crew size,
    power levels, and operational status.
    This class creates a SpaceStation model and
    acts as a validation system for this critical data.
    """
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    # ge = Greater or equal / le = Less or equal
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True  # Default value
    notes: Optional[str] = Field(default=None, max_length=200)


def main() -> None:
    print("Space Station Data Validation")
    try:
        station = SpaceStation(
            station_id="A01",
            name="Orion Station",
            crew_size=12,
            power_level=87.5,
            oxygen_level=92.3,
            last_maintenance=datetime.now(),
            notes="All systems stable"
        )
        print("=========================")
        print("Valid Station Information")
        print(station)

        invalid_station = SpaceStation(
            station_id="B02",
            name="Broken Station",
            crew_size=25,
            power_level=70.0,
            oxygen_level=80.0,
            last_maintenance=datetime.now()
        )

    except ValidationError as error:
        print("\n=======================")
        print("Validation error:")
        print(error)


if __name__ == "__main__":
    main()