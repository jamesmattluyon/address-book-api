from pydantic import BaseModel, Field, ConfigDict


class AddressBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)

    street: str | None = None

    city: str | None = None

    latitude: float = Field(..., ge=-90, le=90)

    longitude: float = Field(..., ge=-180, le=180)


class AddressCreate(AddressBase):
    pass


class AddressUpdate(BaseModel):
    name: str | None = None

    street: str | None = None

    city: str | None = None

    latitude: float | None = Field(default=None, ge=-90, le=90)

    longitude: float | None = Field(default=None, ge=-180, le=180)


class AddressResponse(AddressBase):
    id: int

    model_config = ConfigDict(from_attributes=True)