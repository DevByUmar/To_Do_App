# Professional Todo List Manager

A professional, full-featured task management application with modern card-based UI, comprehensive task management features, data persistence using JSON, and color-coded priority system. Built for Windows using Python and CustomTkinter.

## 🌟 Features

### Task Management
- **Create, Read, Update, Delete (CRUD)**: Full task management capabilities with smooth interactions
- **Task Completion**: Mark tasks as done/undone with intuitive checkboxes
- **Detailed Tasks**: Add title, description, priority, category, and due dates

### Visual Organization
- **Color-Coded Priorities**: High (Red), Medium (Orange), Low (Blue), None (Gray)
- **Category Management**: Organize tasks into Work, Personal, Shopping, Health, Other
- **Due Date Tracking**: Visual indicators for due dates, overdue tasks, and tasks due today/this week
- **Card-Based UI**: Clean, modern task cards with intuitive information layout

### Advanced Features
- **Real-time Search**: Instantly filter tasks by title or description
- **Multiple Filter Options**: Filter by completion status, priority, category, due date, and more
- **Sorting Options**: Sort by date created, due date, priority, or alphabetically
- **Statistics Dashboard**: Track completion rates, priority distribution, and category counts
- **CSV Export**: Export all tasks to spreadsheet format
- **Data Persistence**: Automatic saving to JSON file with data recovery capabilities

### User Experience
- **Keyboard Shortcuts**: Ctrl+N (New Task), Ctrl+F (Search), Ctrl+E (Export)
- **Intuitive UI**: Professional business design with light theme
- **Responsive Design**: Adapts to window resizing with minimum dimensions
- **Confirmation Dialogs**: Prevent accidental data loss with confirmations

## 🛠️ Technology Stack

- **Language**: Python 3.8+
- **GUI Framework**: CustomTkinter (Modern Tkinter extension)
- **Date Picker**: tkcalendar for date selection
- **Data Storage**: JSON file (`tasks.json`)
- **Platform**: Windows (primary), cross-platform compatible

## 📋 Requirements

- Python 3.8 or higher
- CustomTkinter (`pip install customtkinter`)
- tkcalendar (`pip install tkcalendar`)

## 📦 Dependencies Installation

To install all required dependencies, run:

```bash
pip install customtkinter tkcalendar
```

For a complete setup using a requirements file:
```bash
pip install -r requirements.txt
```

The application will automatically create a `tasks.json` file in the same directory to store your tasks.

## 🚀 Installation

1. Clone or download this repository to your local machine
2. Install the required dependencies:
   ```bash
   pip install customtkinter tkcalendar
   ```
3. Run the application:
   ```bash
   python todo_app.py
   ```

## 📖 Usage

### Getting Started
1. Launch the application to see an empty task list
2. Click the "+ New Task" button or press `Ctrl+N` to create your first task
3. Enter task details in the dialog and click "Add Task"

### Creating Tasks
1. Click "+ New Task" button or press `Ctrl+N`
2. Fill in the task details:
   - Title (required, max 100 characters)
   - Description (optional, max 500 characters)
   - Priority (High, Medium, Low, or None)
   - Category (Work, Personal, Shopping, Health, Other)
   - Due Date (optional)
3. Click "Add Task" to save

### Managing Tasks
- **Edit**: Click the "Edit" button on a task card or double-click the card itself
- **Complete**: Check the checkbox on the left side of the task card
- **Delete**: Click the "Delete" button on a task card (with confirmation)
- **Search**: Type in the search box at the top to filter tasks in real-time

### Filtering and Sorting
- Use the filter dropdown to show specific task types (completed, pending, priority levels, categories, etc.)
- Use the sort dropdown to reorganize tasks by various criteria
- Click on category names in the sidebar to filter by that category

### Statistics and Export
- View task statistics in the sidebar (total, completed, pending, overdue tasks)
- Export all tasks to CSV by clicking the "Export CSV" button
- Clear all tasks with the "Clear All" button (with confirmation)

## 🗂️ File Structure

```
todo-list-manager/
├── todo_app.py          # Main application code
├── todo_spec.md         # Complete project specification
├── tasks.json           # Task data storage (auto-created)
├── README.md            # This documentation
└── requirements.txt     # Python dependencies
```

## 📊 Data Structure

Tasks are stored in `tasks.json` with the following structure:
```json
{
  "tasks": [
    {
      "id": "uuid-string",
      "title": "Task title",
      "description": "Task description",
      "priority": "high|medium|low|none",
      "category": "Work|Personal|Shopping|Health|Other",
      "due_date": "2025-10-15",
      "completed": false,
      "created_date": "2025-10-10T14:30:00",
      "completed_date": null
    }
  ],
  "categories": ["Work", "Personal", "Shopping", "Health", "Other"],
  "settings": {
    "last_sort": "date_created_desc",
    "theme": "light"
  }
}
```

## 🎯 Keyboard Shortcuts

- `Ctrl+N`: Open new task dialog
- `Ctrl+F`: Focus on search box
- `Ctrl+E`: Export to CSV

## 🔧 Customization

You can modify the default categories by editing the `default_categories` in the DataManager class in `todo_app.py`.

## 📝 Notes

- The application automatically saves all changes to `tasks.json`
- In case of JSON corruption, the app creates a backup and starts fresh
- The UI features a professional light theme with color-coded priorities
- All data is stored locally on your machine

## 🚧 Future Enhancements

Possible future improvements include cloud sync, mobile app, recurring tasks, and task attachments (currently not implemented).

## 🤝 Contributing

Contributions to improve the application are welcome. Please ensure that any modifications follow the existing code style and maintain the professional UI design.