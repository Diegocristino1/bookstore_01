from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.product import Product
from app.schemas.product import PaginatedProductResponse, ProductCreate, ProductResponse

router = APIRouter(prefix="/bookstore/v1/product", tags=["products"])


@router.get("/", response_model=PaginatedProductResponse)
def list_products(db: Session = Depends(get_db)) -> PaginatedProductResponse:
    products = db.query(Product).order_by(Product.id.asc()).all()
    return PaginatedProductResponse(count=len(products), next=None, previous=None, results=products)


@router.post("/", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(payload: ProductCreate, db: Session = Depends(get_db)) -> Product:
    product = Product(
        title=payload.title,
        description=payload.description,
        price=payload.price,
        active=payload.active,
        category=payload.category,
    )
    db.add(product)
    db.commit()
    db.refresh(product)
    return product
