# flask-api-boilerplate/app/api/routes.py
from flask import jsonify, request
from . import api_bp # Import the blueprint
from .auth import token_required
from .schemas import DataItemSchema, UpdateItemSchema
from pydantic import ValidationError # Import ValidationError from pydantic

# --- In-memory "Database" (for demonstration purposes) ---
db = [
    {"id": 1, "name": "item_A", "value": 100, "description": "First item"},
    {"id": 2, "name": "item_B", "value": 200, "description": "Second item"}
]
next_id = 3

# --- Health Check Endpoint ---
@api_bp.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'ok', 'message': 'API is running!'}), 200

# --- Protected Data Endpoint ---
@api_bp.route('/data', methods=['GET'])
@token_required
def get_all_data():
    # In a real app, you'd query a database
    return jsonify(db), 200

# --- Create Data Endpoint ---
@api_bp.route('/data', methods=['POST'])
@token_required
def create_data_item():
    global next_id
    try:
        # Validate request data using Pydantic schema
        data = DataItemSchema.model_validate(request.json)
        
        new_item = {"id": next_id, **data.model_dump()}
        db.append(new_item)
        next_id += 1
        return jsonify(new_item), 201
    except ValidationError as e:
        return jsonify({"message": "Validation error", "errors": e.errors()}), 400
    except Exception as e:
        return jsonify({"message": f"An unexpected error occurred: {str(e)}"}), 500

# --- Get Single Data Item Endpoint ---
@api_bp.route('/data/<int:item_id>', methods=['GET'])
@token_required
def get_data_item(item_id):
    item = next((item for item in db if item['id'] == item_id), None)
    if item:
        return jsonify(item), 200
    return jsonify({'message': 'Item not found'}), 404

# --- Update Data Item Endpoint ---
@api_bp.route('/data/<int:item_id>', methods=['PUT'])
@token_required
def update_data_item(item_id):
    item = next((item for item in db if item['id'] == item_id), None)
    if not item:
        return jsonify({'message': 'Item not found'}), 404
    
    try:
        # Validate request data using Pydantic schema for updates
        update_data = UpdateItemSchema.model_validate(request.json)
        
        # Update fields that are provided
        for key, value in update_data.model_dump(exclude_unset=True).items():
            item[key] = value

        return jsonify(item), 200
    except ValidationError as e:
        return jsonify({"message": "Validation error", "errors": e.errors()}), 400
    except Exception as e:
        return jsonify({"message": f"An unexpected error occurred: {str(e)}"}), 500

# --- Delete Data Item Endpoint ---
@api_bp.route('/data/<int:item_id>', methods=['DELETE'])
@token_required
def delete_data_item(item_id):
    global db
    original_len = len(db)
    db = [item for item in db if item['id'] != item_id]
    if len(db) < original_len:
        return jsonify({'message': 'Item deleted'}), 200
    return jsonify({'message': 'Item not found'}), 404
