from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Addresses(BaseModel):
    user_id: int
    address_label: Optional[str]=None
    recipient_name: str
    street_address_1: str
    street_address_2: Optional[str]=None
    city: str
    state_province: str
    postal_code: str
    country_code: str
    is_default: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadAddresses(BaseModel):
    user_id: int
    address_label: Optional[str]=None
    recipient_name: str
    street_address_1: str
    street_address_2: Optional[str]=None
    city: str
    state_province: str
    postal_code: str
    country_code: str
    is_default: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CartItems(BaseModel):
    user_id: int
    variant_id: int
    quantity: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadCartItems(BaseModel):
    user_id: int
    variant_id: int
    quantity: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    category_name: str
    category_slug: str
    category_description: Optional[str]=None
    display_order: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadCategories(BaseModel):
    category_name: str
    category_slug: str
    category_description: Optional[str]=None
    display_order: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class DiscountCodes(BaseModel):
    code_value: str
    discount_type: str
    discount_value: float
    usage_limit: Optional[Union[int, float]]=None
    times_used: Optional[Union[int, float]]=None
    min_order_amount: Optional[float]=None
    expires_at_dt: Optional[Any]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadDiscountCodes(BaseModel):
    code_value: str
    discount_type: str
    discount_value: float
    usage_limit: Optional[Union[int, float]]=None
    times_used: Optional[Union[int, float]]=None
    min_order_amount: Optional[float]=None
    expires_at_dt: Optional[Any]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class FeaturedDrops(BaseModel):
    drop_title: str
    drop_subtitle: Optional[str]=None
    banner_image_url: str
    link_url: Optional[str]=None
    display_order: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    starts_at_dt: Optional[Any]=None
    ends_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadFeaturedDrops(BaseModel):
    drop_title: str
    drop_subtitle: Optional[str]=None
    banner_image_url: str
    link_url: Optional[str]=None
    display_order: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    starts_at_dt: Optional[Any]=None
    ends_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class OrderItems(BaseModel):
    order_id: int
    variant_id: int
    product_name_snapshot: str
    variant_snapshot: Optional[str]=None
    quantity: int
    unit_price: float
    created_at_dt: Optional[Any]=None


class ReadOrderItems(BaseModel):
    order_id: int
    variant_id: int
    product_name_snapshot: str
    variant_snapshot: Optional[str]=None
    quantity: int
    unit_price: float
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Orders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    customer_name: str
    customer_email: str
    shipping_address_id: Optional[Union[int, float]]=None
    total_amount: float
    discount_code_id: Optional[Union[int, float]]=None
    discount_amount: Optional[float]=None
    order_status: str
    tracking_number: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    customer_name: str
    customer_email: str
    shipping_address_id: Optional[Union[int, float]]=None
    total_amount: float
    discount_code_id: Optional[Union[int, float]]=None
    discount_amount: Optional[float]=None
    order_status: str
    tracking_number: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ProductImages(BaseModel):
    product_id: int
    image_url: str
    alt_text: Optional[str]=None
    display_order: Optional[Union[int, float]]=None
    is_primary: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadProductImages(BaseModel):
    product_id: int
    image_url: str
    alt_text: Optional[str]=None
    display_order: Optional[Union[int, float]]=None
    is_primary: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ProductVariants(BaseModel):
    product_id: int
    variant_sku: str
    variant_size: Optional[str]=None
    variant_color: Optional[str]=None
    price_override: Optional[float]=None
    stock_quantity: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadProductVariants(BaseModel):
    product_id: int
    variant_sku: str
    variant_size: Optional[str]=None
    variant_color: Optional[str]=None
    price_override: Optional[float]=None
    stock_quantity: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    product_name: str
    product_description: Optional[str]=None
    category_id: Optional[Union[int, float]]=None
    base_price: float
    is_featured: Optional[Union[int, float]]=None
    is_published: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadProducts(BaseModel):
    product_name: str
    product_description: Optional[str]=None
    category_id: Optional[Union[int, float]]=None
    base_price: float
    is_featured: Optional[Union[int, float]]=None
    is_published: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: int
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    avatar_url: Optional[str]=None
    updated_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: int
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    avatar_url: Optional[str]=None
    updated_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostProductImages(BaseModel):
    product_id: Union[int, float] = Field(...)
    image_url: str = Field(..., max_length=100)
    alt_text: Optional[str]=None
    display_order: Optional[Union[int, float]]=None
    is_primary: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProductVariants(BaseModel):
    product_id: Union[int, float] = Field(...)
    variant_sku: str = Field(..., max_length=100)
    variant_size: Optional[str]=None
    variant_color: Optional[str]=None
    price_override: Optional[Any]=None
    stock_quantity: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductVariantsId(BaseModel):
    id: str = Field(..., max_length=100)
    product_id: Union[int, float] = Field(...)
    variant_sku: str = Field(..., max_length=100)
    variant_size: Optional[str]=None
    variant_color: Optional[str]=None
    price_override: Optional[Any]=None
    stock_quantity: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductImagesId(BaseModel):
    id: str = Field(..., max_length=100)
    product_id: Union[int, float] = Field(...)
    image_url: str = Field(..., max_length=100)
    alt_text: Optional[str]=None
    display_order: Optional[Union[int, float]]=None
    is_primary: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFeaturedDrops(BaseModel):
    drop_title: str = Field(..., max_length=255)
    drop_subtitle: Optional[str]=None
    banner_image_url: str = Field(..., max_length=100)
    link_url: Optional[str]=None
    display_order: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    starts_at_dt: Optional[str]=None
    ends_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrderItems(BaseModel):
    order_id: Union[int, float] = Field(...)
    variant_id: Union[int, float] = Field(...)
    product_name_snapshot: str = Field(..., max_length=255)
    variant_snapshot: Optional[str]=None
    quantity: Union[int, float] = Field(...)
    unit_price: Any = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDiscountCodes(BaseModel):
    code_value: str = Field(..., max_length=50)
    discount_type: str = Field(..., max_length=20)
    discount_value: Any = Field(...)
    usage_limit: Optional[Union[int, float]]=None
    times_used: Optional[Union[int, float]]=None
    min_order_amount: Optional[Any]=None
    expires_at_dt: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFeaturedDropsId(BaseModel):
    id: str = Field(..., max_length=100)
    drop_title: str = Field(..., max_length=255)
    drop_subtitle: Optional[str]=None
    banner_image_url: str = Field(..., max_length=100)
    link_url: Optional[str]=None
    display_order: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    starts_at_dt: Optional[str]=None
    ends_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: Union[int, float] = Field(...)
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    avatar_url: Optional[str]=None
    updated_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    avatar_url: Optional[str]=None
    updated_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    category_name: str = Field(..., max_length=100)
    category_slug: str = Field(..., max_length=100)
    category_description: Optional[str]=None
    display_order: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProducts(BaseModel):
    product_name: str = Field(..., max_length=255)
    product_description: Optional[str]=None
    category_id: Optional[Union[int, float]]=None
    base_price: Any = Field(...)
    is_featured: Optional[Union[int, float]]=None
    is_published: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrderItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    order_id: Union[int, float] = Field(...)
    variant_id: Union[int, float] = Field(...)
    product_name_snapshot: str = Field(..., max_length=255)
    variant_snapshot: Optional[str]=None
    quantity: Union[int, float] = Field(...)
    unit_price: Any = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCartItems(BaseModel):
    user_id: Union[int, float] = Field(...)
    variant_id: Union[int, float] = Field(...)
    quantity: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDiscountCodesId(BaseModel):
    id: str = Field(..., max_length=100)
    code_value: str = Field(..., max_length=50)
    discount_type: str = Field(..., max_length=20)
    discount_value: Any = Field(...)
    usage_limit: Optional[Union[int, float]]=None
    times_used: Optional[Union[int, float]]=None
    min_order_amount: Optional[Any]=None
    expires_at_dt: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    customer_name: str = Field(..., max_length=255)
    customer_email: str = Field(..., max_length=255)
    shipping_address_id: Optional[Union[int, float]]=None
    total_amount: Any = Field(...)
    discount_code_id: Optional[Union[int, float]]=None
    discount_amount: Optional[Any]=None
    order_status: str = Field(..., max_length=50)
    tracking_number: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAddresses(BaseModel):
    user_id: Union[int, float] = Field(...)
    address_label: Optional[str]=None
    recipient_name: str = Field(..., max_length=255)
    street_address_1: str = Field(..., max_length=255)
    street_address_2: Optional[str]=None
    city: str = Field(..., max_length=100)
    state_province: str = Field(..., max_length=100)
    postal_code: str = Field(..., max_length=20)
    country_code: str = Field(..., max_length=3)
    is_default: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAddressesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    address_label: Optional[str]=None
    recipient_name: str = Field(..., max_length=255)
    street_address_1: str = Field(..., max_length=255)
    street_address_2: Optional[str]=None
    city: str = Field(..., max_length=100)
    state_province: str = Field(..., max_length=100)
    postal_code: str = Field(..., max_length=20)
    country_code: str = Field(..., max_length=3)
    is_default: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: str = Field(..., max_length=100)
    category_name: str = Field(..., max_length=100)
    category_slug: str = Field(..., max_length=100)
    category_description: Optional[str]=None
    display_order: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: str = Field(..., max_length=100)
    product_name: str = Field(..., max_length=255)
    product_description: Optional[str]=None
    category_id: Optional[Union[int, float]]=None
    base_price: Any = Field(...)
    is_featured: Optional[Union[int, float]]=None
    is_published: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCartItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    variant_id: Union[int, float] = Field(...)
    quantity: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutOrdersId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    customer_name: str = Field(..., max_length=255)
    customer_email: str = Field(..., max_length=255)
    shipping_address_id: Optional[Union[int, float]]=None
    total_amount: Any = Field(...)
    discount_code_id: Optional[Union[int, float]]=None
    discount_amount: Optional[Any]=None
    order_status: str = Field(..., max_length=50)
    tracking_number: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProductImagesIdQueryParams(BaseModel):
    """Query parameter validation for get_product_images_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductVariantsIdQueryParams(BaseModel):
    """Query parameter validation for get_product_variants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductImagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_product_images_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductVariantsIdQueryParams(BaseModel):
    """Query parameter validation for delete_product_variants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFeaturedDropsIdQueryParams(BaseModel):
    """Query parameter validation for get_featured_drops_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDiscountCodesIdQueryParams(BaseModel):
    """Query parameter validation for get_discount_codes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCartItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_cart_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAddressesIdQueryParams(BaseModel):
    """Query parameter validation for get_addresses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFeaturedDropsIdQueryParams(BaseModel):
    """Query parameter validation for delete_featured_drops_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDiscountCodesIdQueryParams(BaseModel):
    """Query parameter validation for delete_discount_codes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAddressesIdQueryParams(BaseModel):
    """Query parameter validation for delete_addresses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCartItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_cart_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
