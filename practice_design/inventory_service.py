from flask import Flask, request, jsonify
from typing import Dict, Any, Tuple

app = Flask(__name__)

# In-memory database for simplicity
inventory: Dict[str, Dict[str, Any]] = {
    "item1": {"name": "Laptop", "quantity": 10},
    "item2": {"name": "Mouse", "quantity": 50}
}
next_id = 3

def create_response(status: str, message: str, data: Any = None, status_code: int = 200) -> Tuple[str, int]:
    """Helper function to create a consistent JSON response."""
    response = {"status": status, "message": message}
    if data is not None:
        response["data"] = data
    return jsonify(response), status_code

@app.route("/items", methods=['GET'])
def get_items() -> Tuple[str, int]:
    """Retrieves all inventory items."""
    return create_response("success", "Items retrieved successfully", inventory)

@app.route("/items", methods=['POST'])
def create_item() -> Tuple[str, int]:
    """Creates a new inventory item."""
    global next_id
    data = request.get_json()
    if not data or 'name' not in data or 'quantity' not in data:
        return create_response("error", "Invalid input. 'name' and 'quantity' are required.", status_code=400)

    item_id = f"item{next_id}"
    inventory[item_id] = {"name": data['name'], "quantity": int(data['quantity'])}
    next_id += 1
    return create_response("success", "Item created successfully", {"item_id": item_id}, status_code=201)

@app.route("/items/<string:item_id>", methods=['GET'])
def get_item(item_id: str) -> Tuple[str, int]:
    """Retrieves a specific inventory item."""
    if item_id not in inventory:
        return create_response("error", "Item not found", status_code=404)
    return create_response("success", "Item retrieved successfully", inventory[item_id])

@app.route("/items/<string:item_id>", methods=['PATCH'])
def update_item(item_id: str) -> Tuple[str, int]:
    """Updates an inventory item's name or quantity."""
    if item_id not in inventory:
        return create_response("error", "Item not found", status_code=404)

    data = request.get_json()
    if not data or ('name' not in data and 'quantity' not in data):
        return create_response("error", "Invalid input. 'name' or 'quantity' must be provided.", status_code=400)

    if 'name' in data:
        inventory[item_id]['name'] = data['name']
    if 'quantity' in data:
        inventory[item_id]['quantity'] = int(data['quantity'])

    return create_response("success", "Item updated successfully", inventory[item_id])

if __name__ == '__main__':
    app.run(debug=True)
