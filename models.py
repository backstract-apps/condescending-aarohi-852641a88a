from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class ParkingLots(Base):
    __tablename__ = 'parking_lots'
    id = Column(Integer, primary_key=True, autoincrement=True )
    admin_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    address = Column(String, primary_key=False )
    geo_lat = Column(Float, primary_key=False )
    geo_lng = Column(Float, primary_key=False )
    total_capacity = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class ParkingFloors(Base):
    __tablename__ = 'parking_floors'
    id = Column(Integer, primary_key=True, autoincrement=True )
    parking_lot_id = Column(Integer, primary_key=False )
    floor_number = Column(Integer, primary_key=False )
    floor_code = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class ParkingSpots(Base):
    __tablename__ = 'parking_spots'
    id = Column(Integer, primary_key=True, autoincrement=True )
    floor_id = Column(Integer, primary_key=False )
    spot_number = Column(String, primary_key=False )
    type = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Vehicles(Base):
    __tablename__ = 'vehicles'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    license_plate = Column(String, primary_key=False )
    make = Column(String, primary_key=False )
    model = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Tariffs(Base):
    __tablename__ = 'tariffs'
    id = Column(Integer, primary_key=True, autoincrement=True )
    parking_lot_id = Column(Integer, primary_key=False )
    spot_type = Column(String, primary_key=False )
    hourly_rate = Column(Float, primary_key=False )
    max_daily_rate = Column(Float, primary_key=False )
    is_dynamic = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Payments(Base):
    __tablename__ = 'payments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    amount = Column(Float, primary_key=False )
    currency = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    transaction_ref = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Bookings(Base):
    __tablename__ = 'bookings'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    parking_spot_id = Column(Integer, primary_key=False )
    payment_id = Column(Integer, primary_key=False )
    start_time = Column(DateTime, primary_key=False )
    end_time = Column(DateTime, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Tickets(Base):
    __tablename__ = 'tickets'
    id = Column(Integer, primary_key=True, autoincrement=True )
    parking_spot_id = Column(Integer, primary_key=False )
    vehicle_id = Column(Integer, primary_key=False )
    entry_time = Column(DateTime, primary_key=False )
    exit_time = Column(DateTime, primary_key=False )
    final_fee = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    payment_id = Column(Integer, primary_key=False )


