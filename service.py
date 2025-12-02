from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_tickets_id(db: Session, id: int):

    query = db.query(models.Tickets)
    query = query.filter(and_(models.Tickets.id == id))

    tickets_one = query.first()

    tickets_one = (
        (
            tickets_one.to_dict()
            if hasattr(tickets_one, "to_dict")
            else vars(tickets_one)
        )
        if tickets_one
        else tickets_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tickets_one": tickets_one},
    }
    return res


async def get_tickets(db: Session):

    query = db.query(models.Tickets)

    tickets_all = query.all()
    tickets_all = (
        [new_data.to_dict() for new_data in tickets_all] if tickets_all else tickets_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tickets_all": tickets_all},
    }
    return res


async def get_vehicles(db: Session):

    query = db.query(models.Vehicles)

    vehicles_all = query.all()
    vehicles_all = (
        [new_data.to_dict() for new_data in vehicles_all]
        if vehicles_all
        else vehicles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_all": vehicles_all},
    }
    return res


async def post_bookings(db: Session, raw_data: schemas.PostBookings):
    user_id: int = raw_data.user_id
    parking_spot_id: int = raw_data.parking_spot_id
    payment_id: int = raw_data.payment_id
    start_time: str = convert_to_datetime(raw_data.start_time)
    end_time: str = convert_to_datetime(raw_data.end_time)
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "end_time": end_time,
        "created_at": created_at,
        "payment_id": payment_id,
        "start_time": start_time,
        "parking_spot_id": parking_spot_id,
    }
    new_bookings = models.Bookings(**record_to_be_added)
    db.add(new_bookings)
    db.commit()
    db.refresh(new_bookings)
    bookings_inserted_record = new_bookings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_inserted_record": bookings_inserted_record},
    }
    return res


async def put_bookings_id(db: Session, raw_data: schemas.PutBookingsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    parking_spot_id: int = raw_data.parking_spot_id
    payment_id: int = raw_data.payment_id
    start_time: str = convert_to_datetime(raw_data.start_time)
    end_time: str = convert_to_datetime(raw_data.end_time)
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))
    bookings_edited_record = query.first()

    if bookings_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "end_time": end_time,
            "created_at": created_at,
            "payment_id": payment_id,
            "start_time": start_time,
            "parking_spot_id": parking_spot_id,
        }.items():
            setattr(bookings_edited_record, key, value)

        db.commit()
        db.refresh(bookings_edited_record)

        bookings_edited_record = (
            bookings_edited_record.to_dict()
            if hasattr(bookings_edited_record, "to_dict")
            else vars(bookings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_edited_record": bookings_edited_record},
    }
    return res


async def delete_bookings_id(db: Session, id: int):

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        bookings_deleted = record_to_delete.to_dict()
    else:
        bookings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_deleted": bookings_deleted},
    }
    return res


async def get_bookings(db: Session):

    query = db.query(models.Bookings)

    bookings_all = query.all()
    bookings_all = (
        [new_data.to_dict() for new_data in bookings_all]
        if bookings_all
        else bookings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_all": bookings_all},
    }
    return res


async def get_bookings_id(db: Session, id: int):

    query = db.query(models.Bookings)
    query = query.filter(and_(models.Bookings.id == id))

    bookings_one = query.first()

    bookings_one = (
        (
            bookings_one.to_dict()
            if hasattr(bookings_one, "to_dict")
            else vars(bookings_one)
        )
        if bookings_one
        else bookings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"bookings_one": bookings_one},
    }
    return res


async def put_tickets_id(db: Session, raw_data: schemas.PutTicketsId):
    id: int = raw_data.id
    parking_spot_id: int = raw_data.parking_spot_id
    vehicle_id: int = raw_data.vehicle_id
    entry_time: str = convert_to_datetime(raw_data.entry_time)
    exit_time: str = convert_to_datetime(raw_data.exit_time)
    final_fee: float = raw_data.final_fee
    status: str = raw_data.status
    payment_id: int = raw_data.payment_id

    query = db.query(models.Tickets)
    query = query.filter(and_(models.Tickets.id == id))
    tickets_edited_record = query.first()

    if tickets_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "exit_time": exit_time,
            "final_fee": final_fee,
            "entry_time": entry_time,
            "payment_id": payment_id,
            "vehicle_id": vehicle_id,
            "parking_spot_id": parking_spot_id,
        }.items():
            setattr(tickets_edited_record, key, value)

        db.commit()
        db.refresh(tickets_edited_record)

        tickets_edited_record = (
            tickets_edited_record.to_dict()
            if hasattr(tickets_edited_record, "to_dict")
            else vars(tickets_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tickets_edited_record": tickets_edited_record},
    }
    return res


async def delete_tickets_id(db: Session, id: int):

    query = db.query(models.Tickets)
    query = query.filter(and_(models.Tickets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tickets_deleted = record_to_delete.to_dict()
    else:
        tickets_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tickets_deleted": tickets_deleted},
    }
    return res


async def put_parking_spots_id(db: Session, raw_data: schemas.PutParkingSpotsId):
    id: int = raw_data.id
    floor_id: int = raw_data.floor_id
    spot_number: str = raw_data.spot_number
    type: str = raw_data.type
    status: str = raw_data.status
    is_active: int = raw_data.is_active
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.ParkingSpots)
    query = query.filter(and_(models.ParkingSpots.id == id))
    parking_spots_edited_record = query.first()

    if parking_spots_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "status": status,
            "floor_id": floor_id,
            "is_active": is_active,
            "updated_at": updated_at,
            "spot_number": spot_number,
        }.items():
            setattr(parking_spots_edited_record, key, value)

        db.commit()
        db.refresh(parking_spots_edited_record)

        parking_spots_edited_record = (
            parking_spots_edited_record.to_dict()
            if hasattr(parking_spots_edited_record, "to_dict")
            else vars(parking_spots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spots_edited_record": parking_spots_edited_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "is_active": is_active,
            "created_at": created_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_parking_lots(db: Session):

    query = db.query(models.ParkingLots)

    parking_lots_all = query.all()
    parking_lots_all = (
        [new_data.to_dict() for new_data in parking_lots_all]
        if parking_lots_all
        else parking_lots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_all": parking_lots_all},
    }
    return res


async def get_parking_floors_id(db: Session, id: int):

    query = db.query(models.ParkingFloors)
    query = query.filter(and_(models.ParkingFloors.id == id))

    parking_floors_one = query.first()

    parking_floors_one = (
        (
            parking_floors_one.to_dict()
            if hasattr(parking_floors_one, "to_dict")
            else vars(parking_floors_one)
        )
        if parking_floors_one
        else parking_floors_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_floors_one": parking_floors_one},
    }
    return res


async def post_tariffs(db: Session, raw_data: schemas.PostTariffs):
    parking_lot_id: int = raw_data.parking_lot_id
    spot_type: str = raw_data.spot_type
    hourly_rate: float = raw_data.hourly_rate
    max_daily_rate: float = raw_data.max_daily_rate
    is_dynamic: int = raw_data.is_dynamic
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "spot_type": spot_type,
        "created_at": created_at,
        "is_dynamic": is_dynamic,
        "hourly_rate": hourly_rate,
        "max_daily_rate": max_daily_rate,
        "parking_lot_id": parking_lot_id,
    }
    new_tariffs = models.Tariffs(**record_to_be_added)
    db.add(new_tariffs)
    db.commit()
    db.refresh(new_tariffs)
    tariffs_inserted_record = new_tariffs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tariffs_inserted_record": tariffs_inserted_record},
    }
    return res


async def delete_vehicles_id(db: Session, id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vehicles_deleted = record_to_delete.to_dict()
    else:
        vehicles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_deleted": vehicles_deleted},
    }
    return res


async def get_tariffs(db: Session):

    query = db.query(models.Tariffs)

    tariffs_all = query.all()
    tariffs_all = (
        [new_data.to_dict() for new_data in tariffs_all] if tariffs_all else tariffs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tariffs_all": tariffs_all},
    }
    return res


async def post_parking_floors(db: Session, raw_data: schemas.PostParkingFloors):
    parking_lot_id: int = raw_data.parking_lot_id
    floor_number: int = raw_data.floor_number
    floor_code: str = raw_data.floor_code
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "created_at": created_at,
        "floor_code": floor_code,
        "floor_number": floor_number,
        "parking_lot_id": parking_lot_id,
    }
    new_parking_floors = models.ParkingFloors(**record_to_be_added)
    db.add(new_parking_floors)
    db.commit()
    db.refresh(new_parking_floors)
    parking_floors_inserted_record = new_parking_floors.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_floors_inserted_record": parking_floors_inserted_record},
    }
    return res


async def get_vehicles_id(db: Session, id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    vehicles_one = query.first()

    vehicles_one = (
        (
            vehicles_one.to_dict()
            if hasattr(vehicles_one, "to_dict")
            else vars(vehicles_one)
        )
        if vehicles_one
        else vehicles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_one": vehicles_one},
    }
    return res


async def post_tickets(db: Session, raw_data: schemas.PostTickets):
    parking_spot_id: int = raw_data.parking_spot_id
    vehicle_id: int = raw_data.vehicle_id
    entry_time: str = convert_to_datetime(raw_data.entry_time)
    exit_time: str = convert_to_datetime(raw_data.exit_time)
    final_fee: float = raw_data.final_fee
    status: str = raw_data.status
    payment_id: int = raw_data.payment_id

    record_to_be_added = {
        "status": status,
        "exit_time": exit_time,
        "final_fee": final_fee,
        "entry_time": entry_time,
        "payment_id": payment_id,
        "vehicle_id": vehicle_id,
        "parking_spot_id": parking_spot_id,
    }
    new_tickets = models.Tickets(**record_to_be_added)
    db.add(new_tickets)
    db.commit()
    db.refresh(new_tickets)
    tickets_inserted_record = new_tickets.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tickets_inserted_record": tickets_inserted_record},
    }
    return res


async def put_payments_id(db: Session, raw_data: schemas.PutPaymentsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    amount: float = raw_data.amount
    currency: str = raw_data.currency
    status: str = raw_data.status
    transaction_ref: str = raw_data.transaction_ref
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))
    payments_edited_record = query.first()

    if payments_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "status": status,
            "user_id": user_id,
            "currency": currency,
            "created_at": created_at,
            "transaction_ref": transaction_ref,
        }.items():
            setattr(payments_edited_record, key, value)

        db.commit()
        db.refresh(payments_edited_record)

        payments_edited_record = (
            payments_edited_record.to_dict()
            if hasattr(payments_edited_record, "to_dict")
            else vars(payments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_edited_record": payments_edited_record},
    }
    return res


async def delete_payments_id(db: Session, id: int):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        payments_deleted = record_to_delete.to_dict()
    else:
        payments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_deleted": payments_deleted},
    }
    return res


async def get_parking_lots_id(db: Session, id: int):

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))

    parking_lots_one = query.first()

    parking_lots_one = (
        (
            parking_lots_one.to_dict()
            if hasattr(parking_lots_one, "to_dict")
            else vars(parking_lots_one)
        )
        if parking_lots_one
        else parking_lots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_one": parking_lots_one},
    }
    return res


async def post_parking_lots(db: Session, raw_data: schemas.PostParkingLots):
    admin_id: int = raw_data.admin_id
    name: str = raw_data.name
    address: str = raw_data.address
    geo_lat: float = raw_data.geo_lat
    geo_lng: float = raw_data.geo_lng
    total_capacity: int = raw_data.total_capacity
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "address": address,
        "geo_lat": geo_lat,
        "geo_lng": geo_lng,
        "admin_id": admin_id,
        "created_at": created_at,
        "total_capacity": total_capacity,
    }
    new_parking_lots = models.ParkingLots(**record_to_be_added)
    db.add(new_parking_lots)
    db.commit()
    db.refresh(new_parking_lots)
    parking_lots_inserted_record = new_parking_lots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_inserted_record": parking_lots_inserted_record},
    }
    return res


async def put_parking_lots_id(db: Session, raw_data: schemas.PutParkingLotsId):
    id: int = raw_data.id
    admin_id: int = raw_data.admin_id
    name: str = raw_data.name
    address: str = raw_data.address
    geo_lat: float = raw_data.geo_lat
    geo_lng: float = raw_data.geo_lng
    total_capacity: int = raw_data.total_capacity
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))
    parking_lots_edited_record = query.first()

    if parking_lots_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "address": address,
            "geo_lat": geo_lat,
            "geo_lng": geo_lng,
            "admin_id": admin_id,
            "created_at": created_at,
            "total_capacity": total_capacity,
        }.items():
            setattr(parking_lots_edited_record, key, value)

        db.commit()
        db.refresh(parking_lots_edited_record)

        parking_lots_edited_record = (
            parking_lots_edited_record.to_dict()
            if hasattr(parking_lots_edited_record, "to_dict")
            else vars(parking_lots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_edited_record": parking_lots_edited_record},
    }
    return res


async def delete_parking_lots_id(db: Session, id: int):

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_lots_deleted = record_to_delete.to_dict()
    else:
        parking_lots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_deleted": parking_lots_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_parking_spots(db: Session, raw_data: schemas.PostParkingSpots):
    floor_id: int = raw_data.floor_id
    spot_number: str = raw_data.spot_number
    type: str = raw_data.type
    status: str = raw_data.status
    is_active: int = raw_data.is_active
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "type": type,
        "status": status,
        "floor_id": floor_id,
        "is_active": is_active,
        "updated_at": updated_at,
        "spot_number": spot_number,
    }
    new_parking_spots = models.ParkingSpots(**record_to_be_added)
    db.add(new_parking_spots)
    db.commit()
    db.refresh(new_parking_spots)
    parking_spots_inserted_record = new_parking_spots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spots_inserted_record": parking_spots_inserted_record},
    }
    return res


async def get_payments(db: Session):

    query = db.query(models.Payments)

    payments_all = query.all()
    payments_all = (
        [new_data.to_dict() for new_data in payments_all]
        if payments_all
        else payments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_all": payments_all},
    }
    return res


async def delete_parking_floors_id(db: Session, id: int):

    query = db.query(models.ParkingFloors)
    query = query.filter(and_(models.ParkingFloors.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_floors_deleted = record_to_delete.to_dict()
    else:
        parking_floors_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_floors_deleted": parking_floors_deleted},
    }
    return res


async def get_tariffs_id(db: Session, id: int):

    query = db.query(models.Tariffs)
    query = query.filter(and_(models.Tariffs.id == id))

    tariffs_one = query.first()

    tariffs_one = (
        (
            tariffs_one.to_dict()
            if hasattr(tariffs_one, "to_dict")
            else vars(tariffs_one)
        )
        if tariffs_one
        else tariffs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tariffs_one": tariffs_one},
    }
    return res


async def post_vehicles(db: Session, raw_data: schemas.PostVehicles):
    user_id: int = raw_data.user_id
    license_plate: str = raw_data.license_plate
    make: str = raw_data.make
    model: str = raw_data.model
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "make": make,
        "model": model,
        "user_id": user_id,
        "created_at": created_at,
        "license_plate": license_plate,
    }
    new_vehicles = models.Vehicles(**record_to_be_added)
    db.add(new_vehicles)
    db.commit()
    db.refresh(new_vehicles)
    vehicles_inserted_record = new_vehicles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_inserted_record": vehicles_inserted_record},
    }
    return res


async def put_tariffs_id(db: Session, raw_data: schemas.PutTariffsId):
    id: int = raw_data.id
    parking_lot_id: int = raw_data.parking_lot_id
    spot_type: str = raw_data.spot_type
    hourly_rate: float = raw_data.hourly_rate
    max_daily_rate: float = raw_data.max_daily_rate
    is_dynamic: int = raw_data.is_dynamic
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Tariffs)
    query = query.filter(and_(models.Tariffs.id == id))
    tariffs_edited_record = query.first()

    if tariffs_edited_record:
        for key, value in {
            "id": id,
            "spot_type": spot_type,
            "created_at": created_at,
            "is_dynamic": is_dynamic,
            "hourly_rate": hourly_rate,
            "max_daily_rate": max_daily_rate,
            "parking_lot_id": parking_lot_id,
        }.items():
            setattr(tariffs_edited_record, key, value)

        db.commit()
        db.refresh(tariffs_edited_record)

        tariffs_edited_record = (
            tariffs_edited_record.to_dict()
            if hasattr(tariffs_edited_record, "to_dict")
            else vars(tariffs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tariffs_edited_record": tariffs_edited_record},
    }
    return res


async def delete_tariffs_id(db: Session, id: int):

    query = db.query(models.Tariffs)
    query = query.filter(and_(models.Tariffs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tariffs_deleted = record_to_delete.to_dict()
    else:
        tariffs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tariffs_deleted": tariffs_deleted},
    }
    return res


async def get_parking_spots(db: Session):

    query = db.query(models.ParkingSpots)

    parking_spots_all = query.all()
    parking_spots_all = (
        [new_data.to_dict() for new_data in parking_spots_all]
        if parking_spots_all
        else parking_spots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spots_all": parking_spots_all},
    }
    return res


async def get_payments_id(db: Session, id: int):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    payments_one = query.first()

    payments_one = (
        (
            payments_one.to_dict()
            if hasattr(payments_one, "to_dict")
            else vars(payments_one)
        )
        if payments_one
        else payments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_one": payments_one},
    }
    return res


async def get_parking_floors(db: Session):

    query = db.query(models.ParkingFloors)

    parking_floors_all = query.all()
    parking_floors_all = (
        [new_data.to_dict() for new_data in parking_floors_all]
        if parking_floors_all
        else parking_floors_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_floors_all": parking_floors_all},
    }
    return res


async def get_parking_spots_id(db: Session, id: int):

    query = db.query(models.ParkingSpots)
    query = query.filter(and_(models.ParkingSpots.id == id))

    parking_spots_one = query.first()

    parking_spots_one = (
        (
            parking_spots_one.to_dict()
            if hasattr(parking_spots_one, "to_dict")
            else vars(parking_spots_one)
        )
        if parking_spots_one
        else parking_spots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spots_one": parking_spots_one},
    }
    return res


async def put_parking_floors_id(db: Session, raw_data: schemas.PutParkingFloorsId):
    id: int = raw_data.id
    parking_lot_id: int = raw_data.parking_lot_id
    floor_number: int = raw_data.floor_number
    floor_code: str = raw_data.floor_code
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.ParkingFloors)
    query = query.filter(and_(models.ParkingFloors.id == id))
    parking_floors_edited_record = query.first()

    if parking_floors_edited_record:
        for key, value in {
            "id": id,
            "created_at": created_at,
            "floor_code": floor_code,
            "floor_number": floor_number,
            "parking_lot_id": parking_lot_id,
        }.items():
            setattr(parking_floors_edited_record, key, value)

        db.commit()
        db.refresh(parking_floors_edited_record)

        parking_floors_edited_record = (
            parking_floors_edited_record.to_dict()
            if hasattr(parking_floors_edited_record, "to_dict")
            else vars(parking_floors_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_floors_edited_record": parking_floors_edited_record},
    }
    return res


async def post_payments(db: Session, raw_data: schemas.PostPayments):
    user_id: int = raw_data.user_id
    amount: float = raw_data.amount
    currency: str = raw_data.currency
    status: str = raw_data.status
    transaction_ref: str = raw_data.transaction_ref
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "amount": amount,
        "status": status,
        "user_id": user_id,
        "currency": currency,
        "created_at": created_at,
        "transaction_ref": transaction_ref,
    }
    new_payments = models.Payments(**record_to_be_added)
    db.add(new_payments)
    db.commit()
    db.refresh(new_payments)
    payments_inserted_record = new_payments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_inserted_record": payments_inserted_record},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "is_active": is_active,
        "created_at": created_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def delete_parking_spots_id(db: Session, id: int):

    query = db.query(models.ParkingSpots)
    query = query.filter(and_(models.ParkingSpots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_spots_deleted = record_to_delete.to_dict()
    else:
        parking_spots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spots_deleted": parking_spots_deleted},
    }
    return res


async def put_vehicles_id(db: Session, raw_data: schemas.PutVehiclesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    license_plate: str = raw_data.license_plate
    make: str = raw_data.make
    model: str = raw_data.model
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))
    vehicles_edited_record = query.first()

    if vehicles_edited_record:
        for key, value in {
            "id": id,
            "make": make,
            "model": model,
            "user_id": user_id,
            "created_at": created_at,
            "license_plate": license_plate,
        }.items():
            setattr(vehicles_edited_record, key, value)

        db.commit()
        db.refresh(vehicles_edited_record)

        vehicles_edited_record = (
            vehicles_edited_record.to_dict()
            if hasattr(vehicles_edited_record, "to_dict")
            else vars(vehicles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_edited_record": vehicles_edited_record},
    }
    return res
