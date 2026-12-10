from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory sample data
items = [
    {"id": 1, "name": "Laptop", "price": 999},
    {"id": 2, "name": "Mouse", "price": 25},
]

# Health check / root endpoint
@app.get("/")
def home():
    return {"status": "ok", "message": "Minimal Flask API is running"}

# GET all items
@app.get("/items")
def get_items():
    return jsonify(items), 200

# GET a single item by ID
@app.get("/items/<int:item_id>")
def get_item(item_id):
    item = next((i for i in items if i["id"] == item_id), None)
    if item is None:
        return {"error": "Item not found"}, 404
    return item, 200

# POST a new item
@app.post("/items")
def create_item():
    data = request.get_json(silent=True)
    if not data or "name" not in data:
        return {"error": "Invalid payload; 'name' is required"}, 400

    new_item = {
        "id": max((i["id"] for i in items), default=0) + 1,
        "name": data["name"],
        "price": data.get("price", 0),
    }
    items.append(new_item)
    return new_item, 201

if __name__ == "__main__":
    app.run(host= "0.0.0.0" , port= 5000 , debug=False)
