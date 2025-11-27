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
    height_cm = Column(Integer, primary_key=False )
    activity_level = Column(String, primary_key=False )
    target_calories = Column(Integer, primary_key=False )
    is_premium = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class FoodItems(Base):
    __tablename__ = 'food_items'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    brand = Column(String, primary_key=False )
    serving_size_g = Column(Float, primary_key=False )
    calories = Column(Integer, primary_key=False )
    protein_g = Column(Float, primary_key=False )
    carbs_g = Column(Float, primary_key=False )
    source = Column(String, primary_key=False )


class LogEntries(Base):
    __tablename__ = 'log_entries'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    food_item_id = Column(Integer, primary_key=False )
    meal_type = Column(String, primary_key=False )
    quantity_multiplier = Column(Float, primary_key=False )
    logged_at = Column(DateTime, primary_key=False )
    is_water = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class WeightLogs(Base):
    __tablename__ = 'weight_logs'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    weight_kg = Column(Float, primary_key=False )
    target_weight_kg = Column(Float, primary_key=False )
    logged_date = Column(Date, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Recipes(Base):
    __tablename__ = 'recipes'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    is_custom = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class RecipeIngredients(Base):
    __tablename__ = 'recipe_ingredients'
    recipe_id = Column(Integer, primary_key=True )
    food_item_id = Column(Integer, primary_key=True )
    quantity_value = Column(Float, primary_key=False )
    quantity_unit = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


