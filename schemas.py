from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    height_cm: Optional[int]=None
    activity_level: Optional[str]=None
    target_calories: Optional[int]=None
    is_premium: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    height_cm: Optional[int]=None
    activity_level: Optional[str]=None
    target_calories: Optional[int]=None
    is_premium: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class FoodItems(BaseModel):
    name: Optional[str]=None
    brand: Optional[str]=None
    serving_size_g: Optional[float]=None
    calories: Optional[int]=None
    protein_g: Optional[float]=None
    carbs_g: Optional[float]=None
    source: Optional[str]=None


class ReadFoodItems(BaseModel):
    name: Optional[str]=None
    brand: Optional[str]=None
    serving_size_g: Optional[float]=None
    calories: Optional[int]=None
    protein_g: Optional[float]=None
    carbs_g: Optional[float]=None
    source: Optional[str]=None
    class Config:
        from_attributes = True


class LogEntries(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    meal_type: Optional[str]=None
    quantity_multiplier: Optional[float]=None
    logged_at: Optional[Any]=None
    is_water: Optional[int]=None
    created_at: Optional[Any]=None


class ReadLogEntries(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    meal_type: Optional[str]=None
    quantity_multiplier: Optional[float]=None
    logged_at: Optional[Any]=None
    is_water: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class WeightLogs(BaseModel):
    user_id: Optional[int]=None
    weight_kg: Optional[float]=None
    target_weight_kg: Optional[float]=None
    logged_date: Optional[datetime.date]=None
    created_at: Optional[Any]=None


class ReadWeightLogs(BaseModel):
    user_id: Optional[int]=None
    weight_kg: Optional[float]=None
    target_weight_kg: Optional[float]=None
    logged_date: Optional[datetime.date]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    is_custom: Optional[int]=None
    created_at: Optional[Any]=None


class ReadRecipes(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    is_custom: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class RecipeIngredients(BaseModel):
    recipe_id: int
    food_item_id: int
    quantity_value: Optional[float]=None
    quantity_unit: Optional[str]=None
    created_at: Optional[Any]=None


class ReadRecipeIngredients(BaseModel):
    recipe_id: int
    food_item_id: int
    quantity_value: Optional[float]=None
    quantity_unit: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostFoodItems(BaseModel):
    name: Optional[str]=None
    brand: Optional[str]=None
    serving_size_g: Optional[Any]=None
    calories: Optional[int]=None
    protein_g: Optional[Any]=None
    carbs_g: Optional[Any]=None
    source: Optional[str]=None

    class Config:
        from_attributes = True



class PutFoodItemsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    brand: Optional[str]=None
    serving_size_g: Optional[Any]=None
    calories: Optional[int]=None
    protein_g: Optional[Any]=None
    carbs_g: Optional[Any]=None
    source: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    height_cm: Optional[int]=None
    activity_level: Optional[str]=None
    target_calories: Optional[int]=None
    is_premium: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    height_cm: Optional[int]=None
    activity_level: Optional[str]=None
    target_calories: Optional[int]=None
    is_premium: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLogEntries(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    meal_type: Optional[str]=None
    quantity_multiplier: Optional[Any]=None
    logged_at: Optional[str]=None
    is_water: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutLogEntriesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    meal_type: Optional[str]=None
    quantity_multiplier: Optional[Any]=None
    logged_at: Optional[str]=None
    is_water: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostRecipeIngredients(BaseModel):
    recipe_id: Optional[int]=None
    food_item_id: Optional[int]=None
    quantity_value: Optional[Any]=None
    quantity_unit: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipeIngredientsRecipeId(BaseModel):
    recipe_id: Optional[int]=None
    food_item_id: Optional[int]=None
    quantity_value: Optional[Any]=None
    quantity_unit: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostRecipes(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    is_custom: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    is_custom: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostWeightLogs(BaseModel):
    user_id: Optional[int]=None
    weight_kg: Optional[Any]=None
    target_weight_kg: Optional[Any]=None
    logged_date: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutWeightLogsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    weight_kg: Optional[Any]=None
    target_weight_kg: Optional[Any]=None
    logged_date: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLogEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_log_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipeIngredientsRecipeIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipe_ingredients_recipe_id"""
    recipe_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWeightLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_weight_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWeightLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_weight_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLogEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_log_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipeIngredientsRecipeIdQueryParams(BaseModel):
    """Query parameter validation for get_recipe_ingredients_recipe_id"""
    recipe_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True
