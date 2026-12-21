from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()


# Mahsulot modeli: name (matn) va price (son, 0 dan katta)
class Item(BaseModel):
    name: str
    price: float = Field(gt=0)


# Ma'lumotlar xotiradagi ro'yxatda saqlanadi
items = []


# 1) Barcha mahsulotlar ro'yxati
@app.get("/items")
def get_items():
    return items


# 2) Yangi mahsulot qo'shish (201 status kodi)
@app.post("/items", status_code=201)
def add_item(item: Item):
    items.append(item)
    return item


# 3) Indeks bo'yicha bitta mahsulot, topilmasa 404
@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id < 0 or item_id >= len(items):
        raise HTTPException(status_code=404, detail="Mahsulot topilmadi")
    return items[item_id]
