# flask-api-boilerplate/tests/test_api.py
import pytest
import json
import os
from unittest.mock import patch

# Set a dummy API_KEY for testing environment
os.environ['API_KEY'] = 'test_api_key'
os.environ['SECRET_KEY'] = 'test_secret_key'

from flask_api_boilerplate.app import create_app

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

# --- Helper for authenticated requests ---
def auth_header(api_key):
    return {'X-API-KEY': api_key}

# --- Test Health Check ---
def test_health_check(client):
    response = client.get('/api/v1/health')
    assert response.status_code == 200
    assert json.loads(response.data) == {'status': 'ok', 'message': 'API is running!'}

# --- Test Protected Endpoint (GET /data) ---
def test_get_all_data_unauthorized(client):
    response = client.get('/api/v1/data')
    assert response.status_code == 401
    assert json.loads(response.data) == {'message': 'API Key is missing!'}

def test_get_all_data_invalid_key(client):
    response = client.get('/api/v1/data', headers=auth_header('wrong_key'))
    assert response.status_code == 401
    assert json.loads(response.data) == {'message': 'API Key is invalid!'}

def test_get_all_data_authorized(client):
    response = client.get('/api/v1/data', headers=auth_header('test_api_key'))
    assert response.status_code == 200
    data = json.loads(response.data)
    assert isinstance(data, list)
    assert len(data) > 0 # Check if dummy data exists

# --- Test Create Data (POST /data) ---
def test_create_data_item_authorized(client):
    payload = {"name": "new_item", "value": 300, "description": "A new test item"}
    response = client.post('/api/v1/data', headers=auth_header('test_api_key'), json=payload)
    assert response.status_code == 201
    data = json.loads(response.data)
    assert data['name'] == 'new_item'
    assert data['value'] == 300

def test_create_data_item_invalid_data(client):
    payload = {"name": "invalid", "value": -50} # Value cannot be negative
    response = client.post('/api/v1/data', headers=auth_header('test_api_key'), json=payload)
    assert response.status_code == 400
    assert "Validation error" in json.loads(response.data)['message']

# --- Test Get Single Data Item (GET /data/<id>) ---
def test_get_single_data_item_authorized(client):
    response = client.get('/api/v1/data/1', headers=auth_header('test_api_key'))
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['id'] == 1

def test_get_single_data_item_not_found(client):
    response = client.get('/api/v1/data/999', headers=auth_header('test_api_key'))
    assert response.status_code == 404
    assert json.loads(response.data) == {'message': 'Item not found'}

# --- Test Update Data Item (PUT /data/<id>) ---
def test_update_data_item_authorized(client):
    payload = {"value": 500}
    response = client.put('/api/v1/data/1', headers=auth_header('test_api_key'), json=payload)
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['id'] == 1
    assert data['value'] == 500

def test_update_data_item_not_found(client):
    payload = {"value": 500}
    response = client.put('/api/v1/data/999', headers=auth_header('test_api_key'), json=payload)
    assert response.status_code == 404

def test_update_data_item_invalid_data(client):
    payload = {"value": -100}
    response = client.put('/api/v1/data/1', headers=auth_header('test_api_key'), json=payload)
    assert response.status_code == 400

# --- Test Delete Data Item (DELETE /data/<id>) ---
def test_delete_data_item_authorized(client):
    response = client.delete('/api/v1/data/1', headers=auth_header('test_api_key'))
    assert response.status_code == 200
    assert json.loads(response.data) == {'message': 'Item deleted'}

def test_delete_data_item_not_found(client):
    response = client.delete('/api/v1/data/999', headers=auth_header('test_api_key'))
    assert response.status_code == 404
