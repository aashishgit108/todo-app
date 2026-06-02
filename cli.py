#!/usr/bin/env python3
"""
CLI client for the Todo App
Usage:
    python cli.py add "Task description"
    python cli.py list [all|active|completed]
    python cli.py complete <task_id>
    python cli.py delete <task_id>
    python cli.py clear
    python cli.py stats
"""

import argparse
import sys
import requests
from tabulate import tabulate
from datetime import datetime

# API base URL
API_BASE_URL = 'http://localhost:5000/api'

class TodoClient:
    """CLI client for Todo API"""
    
    def __init__(self, base_url: str = API_BASE_URL):
        self.base_url = base_url
    
    def add_todo(self, text: str) -> bool:
        """Add a new todo"""
        try:
            response = requests.post(
                f'{self.base_url}/todos',
                json={'text': text}
            )
            
            if response.status_code == 201:
                data = response.json()
                print(f"✅ Todo added: {data['todo']['text']}")
                return True
            else:
                print(f"❌ Error: {response.json()['error']}")
                return False
        except requests.ConnectionError:
            print("❌ Error: Could not connect to server")
            return False
    
    def list_todos(self, filter_type: str = 'all') -> bool:
        """List todos with optional filtering"""
        try:
            response = requests.get(
                f'{self.base_url}/todos',
                params={'filter': filter_type}
            )
            
            if response.status_code == 200:
                data = response.json()
                todos = data['todos']
                
                if not todos:
                    print(f"📭 No {filter_type} todos found")
                    return True
                
                # Prepare table data
                table_data = []
                for todo in todos:
                    status = "✓" if todo['completed'] else "○"
                    created = datetime.fromisoformat(todo['createdAt']).strftime('%Y-%m-%d %H:%M')
                    table_data.append([
                        todo['id'],
                        status,
                        todo['text'],
                        created
                    ])
                
                headers = ['ID', 'Status', 'Task', 'Created']
                print(f"\n📋 {filter_type.capitalize()} Tasks ({len(todos)}):")
                print(tabulate(table_data, headers=headers, tablefmt='grid'))
                return True
            else:
                print(f"❌ Error: {response.json()['error']}")
                return False
        except requests.ConnectionError:
            print("❌ Error: Could not connect to server")
            return False
    
    def toggle_todo(self, todo_id: int) -> bool:
        """Toggle todo completion"""
        try:
            response = requests.put(
                f'{self.base_url}/todos/{todo_id}/toggle'
            )
            
            if response.status_code == 200:
                data = response.json()
                status = "✓" if data['todo']['completed'] else "○"
                print(f"✅ Todo updated [{status}]: {data['todo']['text']}")
                return True
            else:
                print(f"❌ Error: {response.json()['error']}")
                return False
        except requests.ConnectionError:
            print("❌ Error: Could not connect to server")
            return False
    
    def delete_todo(self, todo_id: int) -> bool:
        """Delete a todo"""
        try:
            response = requests.delete(
                f'{self.base_url}/todos/{todo_id}'
            )
            
            if response.status_code == 200:
                print(f"✅ Todo deleted successfully")
                return True
            else:
                print(f"❌ Error: {response.json()['error']}")
                return False
        except requests.ConnectionError:
            print("❌ Error: Could not connect to server")
            return False
    
    def clear_completed(self) -> bool:
        """Clear completed todos"""
        try:
            response = requests.delete(
                f'{self.base_url}/todos/clear-completed'
            )
            
            if response.status_code == 200:
                data = response.json()
                print(f"✅ {data['cleared']} completed todos cleared")
                return True
            else:
                print(f"❌ Error: {response.json()['error']}")
                return False
        except requests.ConnectionError:
            print("❌ Error: Could not connect to server")
            return False
    
    def show_stats(self) -> bool:
        """Show todo statistics"""
        try:
            response = requests.get(f'{self.base_url}/stats')
            
            if response.status_code == 200:
                data = response.json()
                stats = data['stats']
                
                print("\n📊 Todo Statistics:")
                print(f"  Total:     {stats['total']}")
                print(f"  Active:    {stats['active']}")
                print(f"  Completed: {stats['completed']}")
                
                if stats['total'] > 0:
                    percentage = (stats['completed'] / stats['total']) * 100
                    print(f"  Progress:  {percentage:.1f}%")
                print()
                return True
            else:
                print(f"❌ Error: {response.json()['error']}")
                return False
        except requests.ConnectionError:
            print("❌ Error: Could not connect to server")
            return False

def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description='Todo App CLI Client',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  python cli.py add "Buy groceries"
  python cli.py list all
  python cli.py list active
  python cli.py complete 1234567890
  python cli.py delete 1234567890
  python cli.py clear
  python cli.py stats
        '''
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Command to execute')
    
    # Add command
    add_parser = subparsers.add_parser('add', help='Add a new todo')
    add_parser.add_argument('text', help='Todo text')
    
    # List command
    list_parser = subparsers.add_parser('list', help='List todos')
    list_parser.add_argument('filter', nargs='?', default='all', 
                             choices=['all', 'active', 'completed'],
                             help='Filter type (default: all)')
    
    # Complete command
    complete_parser = subparsers.add_parser('complete', help='Toggle todo completion')
    complete_parser.add_argument('id', type=int, help='Todo ID')
    
    # Delete command
    delete_parser = subparsers.add_parser('delete', help='Delete a todo')
    delete_parser.add_argument('id', type=int, help='Todo ID')
    
    # Clear command
    subparsers.add_parser('clear', help='Clear completed todos')
    
    # Stats command
    subparsers.add_parser('stats', help='Show statistics')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    client = TodoClient()
    
    if args.command == 'add':
        client.add_todo(args.text)
    elif args.command == 'list':
        client.list_todos(args.filter)
    elif args.command == 'complete':
        client.toggle_todo(args.id)
    elif args.command == 'delete':
        client.delete_todo(args.id)
    elif args.command == 'clear':
        client.clear_completed()
    elif args.command == 'stats':
        client.show_stats()

if __name__ == '__main__':
    main()