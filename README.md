# Todo App - Python Backend

A complete Todo List application built with Python Flask backend with local JSON storage persistence.

## 🚀 Features

- ✅ **Add/Edit/Delete Tasks** - Full CRUD operations
- ✓ **Mark Complete** - Toggle task completion status
- 💾 **Local Storage** - JSON file-based persistence
- 📊 **Task Statistics** - Total, active, and completed counts
- 🔍 **Filter Tasks** - Filter by All, Active, or Completed
- 🌐 **REST API** - Complete REST API with CORS support
- 🖥️ **CLI Client** - Command-line interface for todo operations
- 🧪 **Full Test Suite** - Comprehensive pytest tests
- 📱 **Cross-platform** - Works on Windows, Mac, Linux

## 🛠️ Tech Stack

- **Python 3.8+** - Programming language
- **Flask** - Web framework
- **Flask-CORS** - Cross-Origin Resource Sharing
- **JSON** - Data persistence
- **pytest** - Testing framework
- **requests** - HTTP client library
- **python-dotenv** - Environment configuration

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/aashishgit108/todo-app.git
cd todo-app
```

2. Create a virtual environment:
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the server:
```bash
python app.py
```

The API will be available at `http://localhost:5000`

## 🎯 Usage

### Using the REST API

#### Get all todos
```bash
curl http://localhost:5000/api/todos
```

#### Get filtered todos
```bash
curl http://localhost:5000/api/todos?filter=active
curl http://localhost:5000/api/todos?filter=completed
```

#### Add a new todo
```bash
curl -X POST http://localhost:5000/api/todos \
  -H "Content-Type: application/json" \
  -d '{"text": "Buy groceries"}'
```

#### Toggle todo completion
```bash
curl -X PUT http://localhost:5000/api/todos/1234567890/toggle
```

#### Update todo
```bash
curl -X PUT http://localhost:5000/api/todos/1234567890 \
  -H "Content-Type: application/json" \
  -d '{"text": "Updated task"}'
```

#### Delete a todo
```bash
curl -X DELETE http://localhost:5000/api/todos/1234567890
```

#### Get statistics
```bash
curl http://localhost:5000/api/stats
```

#### Clear completed todos
```bash
curl -X DELETE http://localhost:5000/api/todos/clear-completed
```

### Using the CLI

```bash
# Add a task
python cli.py add "Buy groceries"

# List all tasks
python cli.py list all

# List active tasks
python cli.py list active

# List completed tasks
python cli.py list completed

# Mark a task as complete
python cli.py complete 1234567890

# Delete a task
python cli.py delete 1234567890

# Clear completed tasks
python cli.py clear

# Show statistics
python cli.py stats
```

## 📁 Project Structure

```
todo-app/
├── app.py                 # Flask application & API routes
├── todo_storage.py        # Storage class for todo persistence
├── cli.py                 # Command-line interface client
├── test_app.py           # Test suite with pytest
├── requirements.txt      # Python dependencies
├── .env                  # Environment configuration
├── .gitignore           # Git ignore rules
└── README.md            # This file
```

## 🔑 API Endpoints

### Todos
- `GET /api/todos` - Get all todos (supports ?filter=all|active|completed)
- `POST /api/todos` - Create a new todo
- `GET /api/todos/<id>` - Get specific todo
- `PUT /api/todos/<id>` - Update a todo
- `PUT /api/todos/<id>/toggle` - Toggle todo completion
- `DELETE /api/todos/<id>` - Delete a todo

### Management
- `DELETE /api/todos/clear-completed` - Clear all completed todos
- `DELETE /api/todos/clear-all` - Clear all todos (use with caution!)
- `GET /api/stats` - Get statistics

### Health
- `GET /` - Health check endpoint

## 🧪 Testing

Run the test suite:
```bash
pytest test_app.py -v
```

Run with coverage:
```bash
pytest test_app.py --cov=app --cov=todo_storage
```

## 📊 Data Structure

Each todo object:
```json
{
  "id": 1717424890000,
  "text": "Buy groceries",
  "completed": false,
  "createdAt": "2024-06-02T12:34:50.000000"
}
```

## 💾 Storage

Todos are stored in `todos.json` in JSON format. The file is created automatically on first run.

To backup your todos:
```bash
cp todos.json todos_backup.json
```

To restore:
```bash
cp todos_backup.json todos.json
```

## 🚀 Deployment

### Deploy to Heroku
```bash
# Install Heroku CLI
# Login to Heroku
heroku login

# Create app
heroku create your-app-name

# Deploy
git push heroku main

# View logs
heroku logs --tail
```

### Deploy to PythonAnywhere
1. Create account on pythonanywhere.com
2. Upload files
3. Create WSGI configuration
4. Enable the web app

### Docker Deployment
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

Build and run:
```bash
docker build -t todo-app .
docker run -p 5000:5000 todo-app
```

## 🔐 Security Notes

- Input validation: Text limited to 100 characters
- CORS enabled for all origins (configure for production)
- No authentication required (add as needed)
- Store sensitive data in .env file

## 📝 Error Handling

All errors return JSON with status code:
- `400` - Bad request
- `404` - Not found
- `500` - Server error

Example error response:
```json
{
  "error": "Todo not found"
}
```

## 🤝 Contributing

Contributions are welcome! Feel free to:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📋 To-Do Features

- [ ] Add due dates
- [ ] Add task categories/tags
- [ ] Add priority levels
- [ ] User authentication
- [ ] Database integration (SQLAlchemy)
- [ ] Email reminders
- [ ] Task sharing
- [ ] Export to CSV/PDF

## 📄 License

This project is open source and available under the MIT License.

## 💡 Tips

1. Keep the virtual environment activated while working
2. Install new dependencies with `pip install package_name`
3. Update requirements with `pip freeze > requirements.txt`
4. Use `.env` for sensitive configuration
5. Run tests before committing

## 🐛 Troubleshooting

**Port 5000 already in use?**
```bash
python app.py --port 8000
```

**Import errors?**
```bash
pip install -r requirements.txt
```

**CLI not connecting?**
```bash
# Make sure Flask server is running in another terminal
python app.py
```

**Want to reset data?**
```bash
rm todos.json
```

## 📧 Support

For questions or issues, create an issue on GitHub or contact the maintainer.

---

Made with ❤️ by Aashish
