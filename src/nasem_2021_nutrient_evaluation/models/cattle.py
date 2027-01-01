from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class DairyCow(BaseModel):
    """
    Represents an individual dairy cow in the DNMS system.
    """

    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    # Identification
    ear_tag: str = Field(
        min_length=1, description="Unique cattle identification number"
    )

    breed: str = Field(default="Holstein Friesian", description="Cattle breed")

    birth_date: date | None = None

    # Body condition and physical characteristics
    body_weight: float = Field(gt=0, description="Body weight in kilograms")

    body_condition_score: float = Field(
        ge=1.0, le=5.0, description="Body condition score, scale 1-5"
    )

    # Reproductive and lactation information
    parity: int = Field(ge=0, description="Number of previous calvings")

    days_in_milk: int | None = Field(
        default=None, ge=0, description="Days since most recent calving"
    )

    milk_yield: float = Field(
        default=0.0, ge=0, description="Daily milk production in liters"
    )

    is_pregnant: bool | None = None

    gestation_days: int | None = Field(default=None, ge=0)

    # Management information
    group: str | None = None

    def display_summary(self):
        """
        Display a simple summary of the cow.
        """

        print(f"\nCow ID: {self.ear_tag}")
        print(f"Breed: {self.breed}")
        print(f"Body Weight: {self.body_weight} kg")
        print(f"BCS: {self.body_condition_score}")
        print(f"Parity: {self.parity}")
        print(f"DIM: {self.days_in_milk}")
        print(f"Milk Production: {self.milk_yield} L/day")
