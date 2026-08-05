def test_create_product(client):
    payload = {
        "title": "test",
        "description": "test",
        "price": 1,
        "active": True,
        "category": [],
    }

    response = client.post("/bookstore/v1/product/", json=payload)

    assert response.status_code == 201
    data = response.json()
    assert data["id"] > 0
    assert data["title"] == payload["title"]
    assert data["description"] == payload["description"]
    assert data["price"] == payload["price"]
    assert data["active"] is True
    assert data["category"] == []


def test_list_products_shape(client):
    products = [
        {
            "title": "test",
            "description": "test",
            "price": 1,
            "active": True,
            "category": [],
        },
        {
            "title": "test",
            "description": "test",
            "price": 1,
            "active": True,
            "category": [],
        },
        {
            "title": "ebac insert postgres",
            "description": "ebac insert postgres",
            "price": 20,
            "active": True,
            "category": [],
        },
    ]

    for product in products:
        create_response = client.post("/bookstore/v1/product/", json=product)
        assert create_response.status_code == 201

    response = client.get("/bookstore/v1/product/")

    assert response.status_code == 200
    data = response.json()
    assert data["count"] == 3
    assert data["next"] is None
    assert data["previous"] is None
    assert isinstance(data["results"], list)
    assert len(data["results"]) == 3

    ids = [item["id"] for item in data["results"]]
    assert all(item_id > 0 for item_id in ids)
    assert ids == sorted(ids)

    first = data["results"][0]
    assert first["title"] == "test"
    assert first["description"] == "test"
    assert first["price"] == 1
    assert first["active"] is True
    assert first["category"] == []

    last = data["results"][-1]
    assert last["title"] == "ebac insert postgres"
    assert last["description"] == "ebac insert postgres"
    assert last["price"] == 20
    assert last["active"] is True
    assert last["category"] == []
