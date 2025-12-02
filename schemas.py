from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingLots(BaseModel):
    admin_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    geo_lat: Optional[float]=None
    geo_lng: Optional[float]=None
    total_capacity: Optional[int]=None
    created_at: Optional[Any]=None


class ReadParkingLots(BaseModel):
    admin_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    geo_lat: Optional[float]=None
    geo_lng: Optional[float]=None
    total_capacity: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingFloors(BaseModel):
    parking_lot_id: Optional[int]=None
    floor_number: Optional[int]=None
    floor_code: Optional[str]=None
    created_at: Optional[Any]=None


class ReadParkingFloors(BaseModel):
    parking_lot_id: Optional[int]=None
    floor_number: Optional[int]=None
    floor_code: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingSpots(BaseModel):
    floor_id: Optional[int]=None
    spot_number: Optional[str]=None
    type: Optional[str]=None
    status: Optional[str]=None
    is_active: Optional[int]=None
    updated_at: Optional[Any]=None


class ReadParkingSpots(BaseModel):
    floor_id: Optional[int]=None
    spot_number: Optional[str]=None
    type: Optional[str]=None
    status: Optional[str]=None
    is_active: Optional[int]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Vehicles(BaseModel):
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None
    created_at: Optional[Any]=None


class ReadVehicles(BaseModel):
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tariffs(BaseModel):
    parking_lot_id: Optional[int]=None
    spot_type: Optional[str]=None
    hourly_rate: Optional[float]=None
    max_daily_rate: Optional[float]=None
    is_dynamic: Optional[int]=None
    created_at: Optional[Any]=None


class ReadTariffs(BaseModel):
    parking_lot_id: Optional[int]=None
    spot_type: Optional[str]=None
    hourly_rate: Optional[float]=None
    max_daily_rate: Optional[float]=None
    is_dynamic: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Payments(BaseModel):
    user_id: Optional[int]=None
    amount: Optional[float]=None
    currency: Optional[str]=None
    status: Optional[str]=None
    transaction_ref: Optional[str]=None
    created_at: Optional[Any]=None


class ReadPayments(BaseModel):
    user_id: Optional[int]=None
    amount: Optional[float]=None
    currency: Optional[str]=None
    status: Optional[str]=None
    transaction_ref: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Bookings(BaseModel):
    user_id: Optional[int]=None
    parking_spot_id: Optional[int]=None
    payment_id: Optional[int]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadBookings(BaseModel):
    user_id: Optional[int]=None
    parking_spot_id: Optional[int]=None
    payment_id: Optional[int]=None
    start_time: Optional[Any]=None
    end_time: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tickets(BaseModel):
    parking_spot_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    entry_time: Optional[Any]=None
    exit_time: Optional[Any]=None
    final_fee: Optional[float]=None
    status: Optional[str]=None
    payment_id: Optional[int]=None


class ReadTickets(BaseModel):
    parking_spot_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    entry_time: Optional[Any]=None
    exit_time: Optional[Any]=None
    final_fee: Optional[float]=None
    status: Optional[str]=None
    payment_id: Optional[int]=None
    class Config:
        from_attributes = True




class PostBookings(BaseModel):
    user_id: Optional[int]=None
    parking_spot_id: Optional[int]=None
    payment_id: Optional[int]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutBookingsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    parking_spot_id: Optional[int]=None
    payment_id: Optional[int]=None
    start_time: Optional[str]=None
    end_time: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTicketsId(BaseModel):
    id: int = Field(...)
    parking_spot_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    entry_time: Optional[str]=None
    exit_time: Optional[str]=None
    final_fee: Optional[Any]=None
    status: Optional[str]=None
    payment_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutParkingSpotsId(BaseModel):
    id: int = Field(...)
    floor_id: Optional[int]=None
    spot_number: Optional[str]=None
    type: Optional[str]=None
    status: Optional[str]=None
    is_active: Optional[int]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTariffs(BaseModel):
    parking_lot_id: Optional[int]=None
    spot_type: Optional[str]=None
    hourly_rate: Optional[Any]=None
    max_daily_rate: Optional[Any]=None
    is_dynamic: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingFloors(BaseModel):
    parking_lot_id: Optional[int]=None
    floor_number: Optional[int]=None
    floor_code: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTickets(BaseModel):
    parking_spot_id: Optional[int]=None
    vehicle_id: Optional[int]=None
    entry_time: Optional[str]=None
    exit_time: Optional[str]=None
    final_fee: Optional[Any]=None
    status: Optional[str]=None
    payment_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutPaymentsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    amount: Optional[Any]=None
    currency: Optional[str]=None
    status: Optional[str]=None
    transaction_ref: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingLots(BaseModel):
    admin_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    geo_lat: Optional[Any]=None
    geo_lng: Optional[Any]=None
    total_capacity: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingLotsId(BaseModel):
    id: int = Field(...)
    admin_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    geo_lat: Optional[Any]=None
    geo_lng: Optional[Any]=None
    total_capacity: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingSpots(BaseModel):
    floor_id: Optional[int]=None
    spot_number: Optional[str]=None
    type: Optional[str]=None
    status: Optional[str]=None
    is_active: Optional[int]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostVehicles(BaseModel):
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTariffsId(BaseModel):
    id: int = Field(...)
    parking_lot_id: Optional[int]=None
    spot_type: Optional[str]=None
    hourly_rate: Optional[Any]=None
    max_daily_rate: Optional[Any]=None
    is_dynamic: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingFloorsId(BaseModel):
    id: int = Field(...)
    parking_lot_id: Optional[int]=None
    floor_number: Optional[int]=None
    floor_code: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPayments(BaseModel):
    user_id: Optional[int]=None
    amount: Optional[Any]=None
    currency: Optional[str]=None
    status: Optional[str]=None
    transaction_ref: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutVehiclesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTicketsIdQueryParams(BaseModel):
    """Query parameter validation for get_tickets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBookingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBookingsIdQueryParams(BaseModel):
    """Query parameter validation for get_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTicketsIdQueryParams(BaseModel):
    """Query parameter validation for delete_tickets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingFloorsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_floors_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVehiclesIdQueryParams(BaseModel):
    """Query parameter validation for delete_vehicles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetVehiclesIdQueryParams(BaseModel):
    """Query parameter validation for get_vehicles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePaymentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingFloorsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_floors_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTariffsIdQueryParams(BaseModel):
    """Query parameter validation for get_tariffs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTariffsIdQueryParams(BaseModel):
    """Query parameter validation for delete_tariffs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPaymentsIdQueryParams(BaseModel):
    """Query parameter validation for get_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingSpotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_spots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingSpotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_spots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
