from fastapi import HTTPException
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.core.logging import logger
from app.models.address import Address
from app.schemas.address import AddressCreate, AddressUpdate
from app.utils.distance import calculate_distance_km


def create_address(
    db: Session,
    payload: AddressCreate,
) -> Address:
    try:
        address = Address(**payload.model_dump())

        db.add(address)

        db.commit()

        db.refresh(address)

        logger.info("Address created successfully")

        return address

    except SQLAlchemyError:
        db.rollback()

        logger.exception("Failed to create address")

        raise HTTPException(
            status_code=500,
            detail="Database operation failed",
        )


def get_addresses(db: Session):
    return db.query(Address).all()


def get_address_by_id(
    db: Session,
    address_id: int,
):
    address = db.query(Address).filter(
        Address.id == address_id
    ).first()

    if not address:
        raise HTTPException(
            status_code=404,
            detail="Address not found",
        )

    return address


def update_address(
    db: Session,
    address_id: int,
    payload: AddressUpdate,
):
    address = get_address_by_id(db, address_id)

    for key, value in payload.model_dump(
        exclude_unset=True
    ).items():
        setattr(address, key, value)

    db.commit()

    db.refresh(address)

    logger.info("Address updated successfully")

    return address


def delete_address(
    db: Session,
    address_id: int,
):
    address = get_address_by_id(db, address_id)

    db.delete(address)

    db.commit()

    logger.info("Address deleted successfully")

    return {"message": "Address deleted successfully"}


def nearby_addresses(
    db: Session,
    latitude: float,
    longitude: float,
    distance_km: float,
):
    addresses = db.query(Address).all()

    nearby = []

    for address in addresses:
        distance = calculate_distance_km(
            latitude,
            longitude,
            address.latitude,
            address.longitude,
        )

        if distance <= distance_km:
            nearby.append(address)

    return nearby