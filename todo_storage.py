import json
import os
from datetime import datetime
from typing import List, Dict, Optional

class TodoStorage:
    """Handles persistent storage of todos using JSON file"""
    
    def __init__(self, filename: str = 'todos.json'):
        self.filename = filename
        self.todos: List[Dict] = []
        self.load_todos()
    
    def load_todos(self) -> None:
        """Load todos from JSON file"""
        try:
            if os.path.exists(self.filename):
                with open(self.filename, 'r') as f:
                    self.todos = json.load(f)
            else:
                self.todos = []
        except (json.JSONDecodeError, IOError) as e:
            print(f"Error loading todos: {e}")
            self.todos = []
    
    def save_todos(self) -> None:
        """Save todos to JSON file"""
        try:
            with open(self.filename, 'w') as f:
                json.dump(self.todos, f, indent=2)
        except IOError as e:
            print(f"Error saving todos: {e}")
    
    def add_todo(self, text: str) -> Dict:
        """Add a new todo"""
        if not text.strip():
            raise ValueError("Task cannot be empty")
        
        if len(text) > 100:
            raise ValueError("Task is too long (max 100 characters)")
        
        todo = {
            'id': int(datetime.now().timestamp() * 1000),
            'text': text.strip(),
            'completed': False,
            'createdAt': datetime.now().isoformat()
        }
        self.todos.insert(0, todo)
        self.save_todos()
        return todo
    
    def get_all_todos(self) -> List[Dict]:
        """Get all todos"""
        return self.todos
    
    def get_active_todos(self) -> List[Dict]:
        """Get only active (incomplete) todos"""
        return [todo for todo in self.todos if not todo['completed']]
    
    def get_completed_todos(self) -> List[Dict]:
        """Get only completed todos"""
        return [todo for todo in self.todos if todo['completed']]
    
    def get_filtered_todos(self, filter_type: str = 'all') -> List[Dict]:
        """Get todos based on filter type"""
        if filter_type == 'active':
            return self.get_active_todos()
        elif filter_type == 'completed':
            return self.get_completed_todos()
        else:
            return self.get_all_todos()
    
    def update_todo(self, todo_id: int, updates: Dict) -> Optional[Dict]:
        """Update a todo by id"""
        for todo in self.todos:
            if todo['id'] == todo_id:
                todo.update(updates)
                self.save_todos()
                return todo
        return None
    
    def toggle_todo(self, todo_id: int) -> Optional[Dict]:
        """Toggle todo completion status"""
        for todo in self.todos:
            if todo['id'] == todo_id:
                todo['completed'] = not todo['completed']
                self.save_todos()
                return todo
        return None
    
    def delete_todo(self, todo_id: int) -> bool:
        """Delete a todo by id"""
        for i, todo in enumerate(self.todos):
            if todo['id'] == todo_id:
                self.todos.pop(i)
                self.save_todos()
                return True
        return False
    
    def clear_completed(self) -> int:
        """Clear all completed todos and return count"""
        initial_count = len(self.todos)
        self.todos = self.get_active_todos()
        self.save_todos()
        return initial_count - len(self.todos)
    
    def get_stats(self) -> Dict:
        """Get todo statistics"""
        total = len(self.todos)
        completed = len(self.get_completed_todos())
        active = total - completed
        
        return {
            'total': total,
            'completed': completed,
            'active': active
        }