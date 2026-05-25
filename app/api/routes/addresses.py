from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.address import (
    AddressCreate,
    AddressResponse,
    AddressUpdate,
)
from app.services.address_service import (
    create_address,
    delete_address,
    get_addresses,
    nearby_addresses,
    update_address,
)

router = APIRouter()


@router.post(
    "/",
    response_model=AddressResponse,
    status_code=201,
)
def create_new_address(
    payload: AddressCreate,
    db: Session = Depends(get_db),
):
    return create_address(db, payload)


@router.get(
    "/",
    response_model=list[AddressResponse],
)
def get_all_addresses(
    db: Session = Depends(get_db),
):
    return get_addresses(db)


@router.put(
    "/{address_id}",
    response_model=AddressResponse,
)
def update_existing_address(
    address_id: int,
    payload: AddressUpdate,
    db: Session = Depends(get_db),
):
    return update_address(
        db,
        address_id,
        payload,
    )


@router.delete("/{address_id}")
def delete_existing_address(
    address_id: int,
    db: Session = Depends(get_db),
):
    return delete_address(
        db,
        address_id,
    )


@router.get(
    "/nearby/",
    response_model=list[AddressResponse],
)
def get_nearby_addresses(
    latitude: float,
    longitude: float,
    distance_km: float,
    db: Session = Depends(get_db),
):
    return nearby_addresses(
        db,
        latitude,
        longitude,
        distance_km,
    )