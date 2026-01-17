from pydantic import (
    BaseModel,
    Field,
    AnyUrl,
    field_validator,
    model_validator,
    computed_field,
    EmailStr,
)
from typing import Annotated, Literal, Optional, List
from uuid import UUID
from datetime import datetime


# CREATE PYDANTIC
class Seller(BaseModel):

    seller_id: UUID
    name: Annotated[str, Field(min_length=3, max_length=50)]
    email: EmailStr
    website: str

    @field_validator("email", mode="after")
    @classmethod
    def validate_email(cls, value: EmailStr) -> str:
        if "@" not in str(value) or "." not in str(value).split("@")[-1]:
            raise ValueError("Invalid email address")
        return value

    @field_validator("website", mode="after")
    @classmethod
    def validate_website(cls, value: str) -> str:
        if not (value.startswith("http://") or value.startswith("https://")):
            raise ValueError("Website must start with http:// or https://")
        return value


class Dimensions_cm(BaseModel):
    length: Annotated[float, Field(gt=0)]
    width: Annotated[float, Field(gt=0)]
    height: Annotated[float, Field(gt=0)]


class Product(BaseModel):
    id: UUID
    sku: Annotated[
        str,
        Field(
            min_length=6,
            max_length=30,
            title="SKU of the product",
            description="Stock Keeping Unit identifier for the product",
        ),
    ]
    name: str
    description: str
    category: str
    brand: str
    price: Annotated[float, Field(ge=0, le=1000000)]
    currency: Literal["INR"] = "INR"
    discount_percent: Annotated[float, Field(ge=0, le=90)]
    stock: Annotated[int, Field(ge=0, default=10)]
    is_active: bool
    rating: Annotated[float, Field(ge=0, le=5)]
    tags: Annotated[Optional[List[str]], Field(default=None, max_length=10)]
    image_urls: Annotated[
        List[AnyUrl], Field(max_length=5, description="Atleast 1 image url")
    ]
    dimensions_cm: Dimensions_cm
    seller: Seller
    created_at: datetime

    @field_validator("sku", mode="after")
    @classmethod
    def validate_sku(cls, value: str) -> str:
        if "-" not in value:
            raise ValueError("SKU must contain a hyphen (-)")
        last = value.split("-")[-1]
        if not (len(last) == 3 and last.isdigit()):
            raise ValueError("SKU must end with a hyphen followed by 3 digits")
        return value

    @model_validator(mode="after")
    def validate_buisness_rules(self):
        if self.stock == 0 and self.is_active:
            raise ValueError("An active product cannot have zero stock")
        return self

    @computed_field
    @property
    def discounted_price(self) -> float:
        discount_amount = (self.discount_percent / 100) * self.price
        return round(self.price - discount_amount, 2)

    @computed_field
    @property
    def product_volume(self) -> float:
        return round(
            self.dimensions_cm.length
            * self.dimensions_cm.width
            * self.dimensions_cm.height,
            2,
        )


# UPDATE PYDANTIC
class SellerUpdate(BaseModel):
    seller_id: Optional[UUID] = None
    name: Optional[Annotated[str, Field(min_length=3, max_length=50)]] = None
    email: Optional[EmailStr] = None
    website: Optional[str] = None

    @field_validator("email", mode="after")
    @classmethod
    def validate_email(cls, value: Optional[EmailStr]) -> Optional[str]:
        if value is None:
            return value
        if "@" not in str(value) or "." not in str(value).split("@")[-1]:
            raise ValueError("Invalid email address")
        return value

    @field_validator("website", mode="after")
    @classmethod
    def validate_website(cls, value: Optional[str]) -> Optional[str]:
        if value is None:
            return value
        if not (value.startswith("http://") or value.startswith("https://")):
            raise ValueError("Website must start with http:// or https://")
        return value


class DimensionsCmUpdate(BaseModel):
    length: Optional[Annotated[float, Field(gt=0)]] = None
    width: Optional[Annotated[float, Field(gt=0)]] = None
    height: Optional[Annotated[float, Field(gt=0)]] = None


class ProductUpdate(BaseModel):
    sku: Optional[str] = None
    name: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    brand: Optional[str] = None
    price: Optional[Annotated[float, Field(ge=0, le=1_000_000)]] = None
    currency: Optional[Literal["INR"]] = None
    discount_percent: Optional[Annotated[float, Field(ge=0, le=90)]] = None
    stock: Optional[Annotated[int, Field(ge=0)]] = None
    is_active: Optional[bool] = None
    rating: Optional[Annotated[float, Field(ge=0, le=5)]] = None
    tags: Optional[Annotated[List[str], Field(max_length=10)]] = None
    image_urls: Optional[Annotated[List[AnyUrl], Field(max_length=5)]] = None
    dimensions_cm: Optional[DimensionsCmUpdate] = None
    seller: Optional[SellerUpdate] = None

    @field_validator("sku", mode="after")
    @classmethod
    def validate_sku(cls, value: Optional[str]) -> Optional[str]:
        if value is None:
            return value
        if "-" not in value:
            raise ValueError("SKU must contain a hyphen (-)")
        last = value.split("-")[-1]
        if not (len(last) == 3 and last.isdigit()):
            raise ValueError("SKU must end with a hyphen followed by 3 digits")
        return value

    @model_validator(mode="after")
    def validate_business_rules(self):
        if self.stock == 0 and self.is_active is True:
            raise ValueError("An active product cannot have zero stock")
        return self

    # @computed_field
    # @property
    # def final_price(self) -> float:
    #     return round(self.price * (1 - self.discount_percent / 100), 2)

    # @computed_field
    # @property
    # def volume_cm3(self) -> float:
    #     d = self.dimensions_cm
    #     return round(d.length * d.width * d.height, 2)
