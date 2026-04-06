from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    primary_goal: Optional[str]=None
    daily_calorie_target: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    primary_goal: Optional[str]=None
    daily_calorie_target: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class FoodItems(BaseModel):
    name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_g: Optional[Union[int, float]]=None
    carbs_g: Optional[Union[int, float]]=None
    fats_g: Optional[Union[int, float]]=None


class ReadFoodItems(BaseModel):
    name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_g: Optional[Union[int, float]]=None
    carbs_g: Optional[Union[int, float]]=None
    fats_g: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class FoodLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    food_item_id: Optional[Union[int, float]]=None
    meal_type: Optional[str]=None
    servings: Optional[float]=None
    log_date_dt: Optional[Any]=None


class ReadFoodLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    food_item_id: Optional[Union[int, float]]=None
    meal_type: Optional[str]=None
    servings: Optional[float]=None
    log_date_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    week_start_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadMealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    week_start_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MealPlanEntries(BaseModel):
    meal_plan_id: Optional[Union[int, float]]=None
    food_item_id: Optional[Union[int, float]]=None
    day_of_week: Optional[Union[int, float]]=None
    meal_type: Optional[str]=None


class ReadMealPlanEntries(BaseModel):
    meal_plan_id: Optional[Union[int, float]]=None
    food_item_id: Optional[Union[int, float]]=None
    day_of_week: Optional[Union[int, float]]=None
    meal_type: Optional[str]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    primary_goal: Optional[str]=None
    daily_calorie_target: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    primary_goal: Optional[str]=None
    daily_calorie_target: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFoodLogs(BaseModel):
    user_id: Optional[int]=None
    food_item_id: Optional[int]=None
    meal_type: Optional[str]=None
    servings: Optional[Any]=None
    log_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    week_start_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFoodItems(BaseModel):
    name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_g: Optional[Union[int, float]]=None
    carbs_g: Optional[Union[int, float]]=None
    fats_g: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutFoodItemsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_g: Optional[Union[int, float]]=None
    carbs_g: Optional[Union[int, float]]=None
    fats_g: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostMealPlanEntries(BaseModel):
    meal_plan_id: Optional[Union[int, float]]=None
    food_item_id: Optional[Union[int, float]]=None
    day_of_week: Optional[Union[int, float]]=None
    meal_type: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealPlanEntriesId(BaseModel):
    id: Union[int, float] = Field(...)
    meal_plan_id: Optional[Union[int, float]]=None
    food_item_id: Optional[Union[int, float]]=None
    day_of_week: Optional[Union[int, float]]=None
    meal_type: Optional[str]=None

    class Config:
        from_attributes = True



class PutFoodLogsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    food_item_id: Optional[Union[int, float]]=None
    meal_type: Optional[str]=None
    servings: Optional[Any]=None
    log_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutMealPlansId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    week_start_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    primary_goal: str = Field(..., max_length=100)
    daily_calorie_target: int = Field(...)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_food_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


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


class GetMealPlanEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_plan_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealPlanEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_plan_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
