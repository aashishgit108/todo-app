from flask import Flask, jsonify, request
from flask_cors import CORS
from todo_storage import TodoStorage
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Initialize todo storage
todo_storage = TodoStorage('todos.json')

# Configuration
app.config['JSON_SORT_KEYS'] = False
app.config['JSONIFY_PRETTYPRINT_REGULAR'] = True

# Error handlers
@app.errorhandler(400)
def bad_request(error):
    return jsonify({'error': 'Bad request', 'message': str(error)}), 400

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found', 'message': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error', 'message': str(error)}), 500

# Routes

@app.route('/', methods=['GET'])
def index():
    """Health check endpoint"""
    return jsonify({
        'status': 'success',
        'message': 'Todo API is running',
        'version': '1.0.0'
    }), 200

@app.route('/api/todos', methods=['GET'])
def get_todos():
    """Get todos with optional filtering"""
    filter_type = request.args.get('filter', 'all')
    
    if filter_type not in ['all', 'active', 'completed']:
        return jsonify({'error': 'Invalid filter type'}), 400
    
    todos = todo_storage.get_filtered_todos(filter_type)
    return jsonify({
        'status': 'success',
        'filter': filter_type,
        'todos': todos,
        'count': len(todos)
    }), 200

@app.route('/api/todos', methods=['POST'])
def create_todo():
    """Create a new todo"""
    data = request.get_json()
    
    if not data or 'text' not in data:
        return jsonify({'error': 'Missing required field: text'}), 400
    
    try:
        todo = todo_storage.add_todo(data['text'])
        return jsonify({
            'status': 'success',
            'message': 'Todo created successfully',
            'todo': todo
        }), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/todos/<int:todo_id>', methods=['GET'])
def get_todo(todo_id):
    """Get a specific todo by id"""
    todos = todo_storage.get_all_todos()
    todo = next((t for t in todos if t['id'] == todo_id), None)
    
    if not todo:
        return jsonify({'error': 'Todo not found'}), 404
    
    return jsonify({
        'status': 'success',
        'todo': todo
    }), 200

@app.route('/api/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    """Update a todo"""
    data = request.get_json()
    
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    # Validate text if provided
    if 'text' in data and data['text']:
        if len(data['text']) > 100:
            return jsonify({'error': 'Task is too long (max 100 characters)'}), 400
    
    todo = todo_storage.update_todo(todo_id, data)
    
    if not todo:
        return jsonify({'error': 'Todo not found'}), 404
    
    return jsonify({
        'status': 'success',
        'message': 'Todo updated successfully',
        'todo': todo
    }), 200

@app.route('/api/todos/<int:todo_id>/toggle', methods=['PUT'])
def toggle_todo(todo_id):
    """Toggle todo completion status"""
    todo = todo_storage.toggle_todo(todo_id)
    
    if not todo:
        return jsonify({'error': 'Todo not found'}), 404
    
    return jsonify({
        'status': 'success',
        'message': 'Todo toggled successfully',
        'todo': todo
    }), 200

@app.route('/api/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    """Delete a todo"""
    success = todo_storage.delete_todo(todo_id)
    
    if not success:
        return jsonify({'error': 'Todo not found'}), 404
    
    return jsonify({
        'status': 'success',
        'message': 'Todo deleted successfully'
    }), 200

@app.route('/api/todos/clear-completed', methods=['DELETE'])
def clear_completed():
    """Clear all completed todos"""
    count = todo_storage.clear_completed()
    
    return jsonify({
        'status': 'success',
        'message': f'Cleared {count} completed todos',
        'cleared': count
    }), 200

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get todo statistics"""
    stats = todo_storage.get_stats()
    
    return jsonify({
        'status': 'success',
        'stats': stats
    }), 200

@app.route('/api/todos/clear-all', methods=['DELETE'])
def clear_all():
    """Clear all todos"""
    count = len(todo_storage.get_all_todos())
    todo_storage.todos = []
    todo_storage.save_todos()
    
    return jsonify({
        'status': 'success',
        'message': f'Cleared all {count} todos',
        'cleared': count
    }), 200

# Run the app
if __name__ == '__main__':
    debug_mode = os.getenv('FLASK_DEBUG', 'True') == 'True'
    port = int(os.getenv('PORT', 5000))
    
    print("=" * 50)
    print("🚀 Todo API Server Running")
    print("=" * 50)
    print(f"Debug Mode: {debug_mode}")
    print(f"Port: {port}")
    print(f"URL: http://localhost:{port}")
    print("=" * 50)
    
    app.run(debug=debug_mode, port=port, host='0.0.0.0')