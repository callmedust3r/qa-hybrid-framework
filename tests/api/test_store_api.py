import requests
from pydantic import BaseModel

class ProductSchema(BaseModel):
    id: int
    title: str
    price: float
    category: str

def test_get_single_product(base_api_url):
    response = requests.get(f"{base_api_url}/products/1")
    
    assert response.status_code == 200
    data = response.json()
    
    product = ProductSchema(**data)
    assert product.id == 1
    assert product.price > 0

def test_get_non_existent_product(base_api_url):
    response = requests.get(f"{base_api_url}/products/999999")
    assert response.status_code == 200
    assert response.text == ""
