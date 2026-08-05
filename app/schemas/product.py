from pydantic import BaseModel, ConfigDict, Field


class ProductCreate(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    description: str = Field(min_length=1, max_length=1000)
    price: int = Field(ge=0)
    active: bool = True
    category: list[str] = Field(default_factory=list)


class ProductResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str
    price: int
    active: bool
    category: list[str]


class PaginatedProductResponse(BaseModel):
    count: int
    next: str | None = None
    previous: str | None = None
    results: list[ProductResponse]
