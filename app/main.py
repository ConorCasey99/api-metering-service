from fastapi import FastAPI, HTTPException
from typing import Dict

from app.config import APP_NAME, APP_ENV
from app.models import Item, ItemCreate

app = FastAPI(title=APP_NAME)

_items: Dict[int, Item] = {}
_next_id: int = 1


@app.get("/")
async def root():
    return {"app": APP_NAME, "env": APP_ENV}


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/items", response_model=list[Item])
async def list_items():
    return list(_items.values())


@app.post("/items", response_model=Item, status_code=201)
async def create_item(payload: ItemCreate):
    global _next_id
    item = Item(id=_next_id, **payload.model_dump())
    _items[_next_id] = item
    _next_id += 1
    return item


@app.get("/items/{item_id}", response_model=Item)
async def get_item(item_id: int):
    if item_id not in _items:
        raise HTTPException(status_code=404, detail="Item not found")
    return _items[item_id]


@app.put("/items/{item_id}", response_model=Item)
async def update_item(item_id: int, payload: ItemCreate):
    if item_id not in _items:
        raise HTTPException(status_code=404, detail="Item not found")
    _items[item_id] = Item(id=item_id, **payload.model_dump())
    return _items[item_id]


@app.delete("/items/{item_id}", status_code=204)
async def delete_item(item_id: int):
    if item_id not in _items:
        raise HTTPException(status_code=404, detail="Item not found")
    del _items[item_id]
