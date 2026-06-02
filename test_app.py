#!/usr/bin/env python3
"""
Test suite for Todo App
Run with: python -m pytest test_app.py -v
"""

import pytest
import json
import os
from app import app, todo_storage
from todo_storage import TodoStorage

@pytest.fixture
def client():
    """Create test client"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

@pytest.fixture
def temp_storage(tmp_path):
    """Create temporary storage for testing"""
    db_file = tmp_path / "test_todos.json"
    storage = TodoStorage(str(db_file))
    return storage

class TestTodoStorage:
    """Test TodoStorage class"""
    
    def test_add_todo(self, temp_storage):
        """Test adding a todo"""
        todo = temp_storage.add_todo("Test task")
        assert todo['text'] == "Test task"
        assert todo['completed'] == False
        assert 'id' in todo
        assert 'createdAt' in todo
    
    def test_add_empty_todo(self, temp_storage):
        """Test adding empty todo raises error"""
        with pytest.raises(ValueError):
            temp_storage.add_todo("")
    
    def test_add_long_todo(self, temp_storage):
        """Test adding todo with more than 100 chars"""
        long_text = "a" * 101
        with pytest.raises(ValueError):
            temp_storage.add_todo(long_text)
    
    def test_get_all_todos(self, temp_storage):
        """Test getting all todos"""
        temp_storage.add_todo("Task 1")
        temp_storage.add_todo("Task 2")
        todos = temp_storage.get_all_todos()
        assert len(todos) == 2
    
    def test_toggle_todo(self, temp_storage):
        """Test toggling todo completion"""
        todo = temp_storage.add_todo("Test task")
        todo_id = todo['id']
        
        toggled = temp_storage.toggle_todo(todo_id)
        assert toggled['completed'] == True
        
        toggled = temp_storage.toggle_todo(todo_id)
        assert toggled['completed'] == False
    
    def test_delete_todo(self, temp_storage):
        """Test deleting a todo"""
        todo = temp_storage.add_todo("Test task")
        todo_id = todo['id']
        
        success = temp_storage.delete_todo(todo_id)
        assert success == True
        assert len(temp_storage.get_all_todos()) == 0
    
    def test_get_stats(self, temp_storage):
        """Test getting statistics"""
        temp_storage.add_todo("Task 1")
        temp_storage.add_todo("Task 2")
        temp_storage.add_todo("Task 3")
        
        temp_storage.toggle_todo(temp_storage.get_all_todos()[0]['id'])
        
        stats = temp_storage.get_stats()
        assert stats['total'] == 3
        assert stats['completed'] == 1
        assert stats['active'] == 2

class TestAPI:
    """Test Flask API endpoints"""
    
    def test_index(self, client):
        """Test index endpoint"""
        response = client.get('/')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['status'] == 'success'
    
    def test_create_todo(self, client):
        """Test creating a todo"""
        response = client.post('/api/todos', 
                              json={'text': 'Test task'})
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['todo']['text'] == 'Test task'
    
    def test_create_todo_missing_text(self, client):
        """Test creating todo without text"""
        response = client.post('/api/todos', json={})
        assert response.status_code == 400
    
    def test_get_todos(self, client):
        """Test getting todos"""
        client.post('/api/todos', json={'text': 'Task 1'})
        client.post('/api/todos', json={'text': 'Task 2'})
        
        response = client.get('/api/todos')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert len(data['todos']) == 2
    
    def test_toggle_todo(self, client):
        """Test toggling todo"""
        todo = client.post('/api/todos', json={'text': 'Test task'}).get_json()['todo']
        todo_id = todo['id']
        
        response = client.put(f'/api/todos/{todo_id}/toggle')
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['todo']['completed'] == True
    
    def test_delete_todo(self, client):
        """Test deleting todo"""
        todo = client.post('/api/todos', json={'text': 'Test task'}).get_json()['todo']
        todo_id = todo['id']
        
        response = client.delete(f'/api/todos/{todo_id}')
        assert response.status_code == 200
        
        # Verify it's deleted
        response = client.get(f'/api/todos/{todo_id}')
        assert response.status_code == 404
    
    def test_get_stats(self, client):
        """Test stats endpoint"""
        client.post('/api/todos', json={'text': 'Task 1'})
        client.post('/api/todos', json={'text': 'Task 2'})
        
        response = client.get('/api/stats')
        assert response.status_code == 200
        data = json.loads(response.data)
        stats = data['stats']
        assert stats['total'] == 2
        assert stats['completed'] == 0
        assert stats['active'] == 2

if __name__ == '__main__':
    pytest.main([__file__, '-v'])