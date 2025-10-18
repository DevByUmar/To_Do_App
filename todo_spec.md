# Professional Todo List Manager - Complete Specification

## 1. Project Overview
A professional, full-featured task management application with modern card-based UI, comprehensive task management features, data persistence using JSON, and color-coded priority system. Built for Windows using Python and CustomTkinter.

## 2. Technology Stack
- **Language**: Python 3.8+
- **GUI Framework**: CustomTkinter
- **Theme**: Professional Business (Light background with professional accents)
- **Data Storage**: JSON file (`tasks.json`)
- **Platform**: Windows (primary), cross-platform compatible

## 3. Complete Feature Set

### 3.1 BASIC Features (CRUD Operations)
- ✅ **Create**: Add new tasks with title
- ✅ **Read**: View all tasks in card layout
- ✅ **Update**: Edit task details
- ✅ **Delete**: Remove tasks with confirmation
- ✅ **Complete**: Mark tasks as done/undone with checkbox
- ✅ **Persist**: Auto-save to JSON file after every change

### 3.2 STANDARD Features
- ✅ **Edit Tasks**: Click to edit title, description, priority, category, due date
- ✅ **Priority Levels**: High (Red), Medium (Orange), Low (Blue), None (Gray)
- ✅ **Due Dates**: Set and display due dates with date picker
- ✅ **Categories/Tags**: Assign categories (Work, Personal, Shopping, Health, Other, Custom)
- ✅ **Search**: Real-time search filter by task title or description
- ✅ **Filter**: Filter by priority, category, or completion status

### 3.3 ADVANCED Features
- ✅ **Sort Tasks**: By date created, due date, priority, alphabetical
- ✅ **Statistics Dashboard**: Show completed vs pending, tasks by priority, tasks by category
- ✅ **Export to CSV**: Export all tasks to spreadsheet format
- ✅ **Bulk Actions**: Select multiple tasks and delete/complete them at once
- ✅ **Task Counter**: Display total tasks, completed, and pending in header
- ✅ **Overdue Indicator**: Highlight overdue tasks in red

### 3.4 EXTRA Features (Color Coding)
- ✅ **Priority Color Coding**: 
  - High Priority: Red accent (#dc3545)
  - Medium Priority: Orange accent (#fd7e14)
  - Low Priority: Blue accent (#0d6efd)
  - No Priority: Gray accent (#6c757d)
- ✅ **Category Color Coding**:
  - Work: Blue (#0d6efd)
  - Personal: Green (#198754)
  - Shopping: Purple (#6f42c1)
  - Health: Pink (#d63384)
  - Other: Gray (#6c757d)
- ✅ **Status Indicators**:
  - Completed: Green checkmark + strikethrough text
  - Overdue: Red border + warning icon
  - Due Today: Yellow highlight

## 4. User Interface Design

### 4.1 Window Specifications
- **Size**: 1000px width × 700px height
- **Resizable**: Yes (allow user to resize)
- **Title**: "Professional Todo Manager"
- **Minimum Size**: 800px × 600px
- **Theme**: Professional Business (Light)

### 4.2 Color Scheme (Professional Business)
- **Background**: #f8f9fa (light gray background)
- **Card Background**: #ffffff (white cards)
- **Primary Accent**: #0d6efd (professional blue)
- **Text Primary**: #212529 (dark text)
- **Text Secondary**: #6c757d (gray text)
- **Border**: #dee2e6 (light borders)
- **Hover**: #e9ecef (light gray hover)
- **Button Primary**: #0d6efd (blue)
- **Button Success**: #198754 (green)
- **Button Danger**: #dc3545 (red)
- **Button Warning**: #fd7e14 (orange)

### 4.3 Layout Structure
```
┌────────────────────────────────────────────────────────────┐
│                Professional Todo Manager          [_][□][X]│
├────────────────────────────────────────────────────────────┤
│  ┌─────────────────────────────────────────────────────┐   │
│  │ HEADER SECTION                                      │   │
│  │ [+ New Task] [Search: ________] [Filter▼] [Sort▼]   │   │
│  │ Total: 15 | Completed: 8 | Pending: 7               │   │
│  └─────────────────────────────────────────────────────┘   │
├────────────────────────────────────────────────────────────┤
│  ┌──────────────────┐  ┌──────────────────────────────┐    │
│  │ SIDEBAR          │  │ MAIN CARD VIEW AREA          │    │
│  │                  │  │ ┌──────────────────────────┐ │    │
│  │ 📊 Statistics    │  │ │ [✓] Task Card 1         │ │    │
│  │ ─────────────    │  │ │ Priority: High 🔴       │ │  │
│  │ Completed: 8     │  │ │ Due: Oct 15, 2025       │ │  │
│  │ Pending: 7       │  │ │ Category: Work          │ │  │
│  │ Overdue: 2       │  │ │ [Edit] [Delete]         │ │  │
│  │                  │  │ └──────────────────────────┘ │  │
│  │ 📁 Categories    │  │                              │  │
│  │ ─────────────   S│  │ ┌──────────────────────────┐ │  │
│  │ Work (5)        C│  │ │ [ ] Task Card 2         │ │  │
│  │ Personal (3)    R│  │ │ Priority: Medium 🟠     │ │  │
│  │ Shopping (2)    O│  │ │ Due: Oct 20, 2025       │ │  │
│  │ Health (1)      L│  │ │ Category: Personal      │ │  │
│  │ Other (4)       L│  │ │ [Edit] [Delete]         │ │  │
│  │                 B│  │ └──────────────────────────┘ │  │
│  │ 🎯 Priorities  A│  │                              │  │
│  │ ─────────────   R│  │ (Scrollable card list)      │  │
│  │ High (3)         │  │                              │  │
│  │ Medium (5)       │  │                              │  │
│  │ Low (2)          │  │                              │  │
│  │                  │  │                              │  │
│  │ [Export CSV]     │  │                              │  │
│  │ [Clear All]      │  │                              │  │
│  └──────────────────┘  └──────────────────────────────┘  │
└────────────────────────────────────────────────────────────┘
```

### 4.4 Task Card Design
Each card includes:
```
┌─────────────────────────────────────────────────┐
│ [✓] Task Title Here                        [⋮]│ ← Priority color bar on left
│ ─────────────────────────────────────────────  │
│ 📝 Short description preview...                │
│ 🏷️ Category: Work    📅 Due: Oct 15, 2025     │
│ 🎯 Priority: High 🔴                           │
│ ───────────────────────────────────────────── │
│ [Edit] [Delete]                Created: Oct 10 │
└─────────────────────────────────────────────────┘
```

### 4.5 Component Specifications

#### Header Section:
- **Height**: 100px
- **+ New Task Button**: 120px × 40px, blue background
- **Search Box**: 250px × 40px, with magnifying glass icon
- **Space between**: Add space between search boc and filter dropdown
- **Filter Dropdown**: 120px × 40px
- **Sort Dropdown**: 120px × 40px
- **Statistics Bar**: Shows counts with icons

#### Sidebar:
- **Width**: 220px
- **Text Color**: Excluding Priorities section,all side bar text color must be #000000ff(Inluding Priorities Heading text)
- **Background**: #f8f9fa
- **Sections**: Statistics, Categories, Priorities, Actions
- **Clickable Items**: Highlight on hover, filter main view on click

#### Main Card Area:
- **Scrollable**: Vertical scroll for many tasks
- **Card Size**: Full width - 240px (accounting for sidebar), auto height
- **Card Spacing**: 15px between cards
- **Cards Per Row**: 1 (stacked vertically)
- **Padding**: 20px all sides

#### Task Cards:
- **Width**: Full available width
- **Min Height**: 140px
- **Border Radius**: 8px
- **Shadow**: Subtle (0 2px 4px rgba(0,0,0,0.1))
- **Border Left**: 5px solid (priority color)
- **Hover Effect**: Slight elevation increase
- **Checkbox**: 24px × 24px, left side
- **Menu Button (⋮)**: Top right corner

## 5. Detailed Feature Specifications

### 5.1 Add New Task
**Trigger**: Click "+ New Task" button or press Ctrl+N

**Modal Dialog Appears**:
```
┌──────────────────────────────────────┐
│  Add New Task                    [X] │
├──────────────────────────────────────┤
│  Title: [________________]           │
│  *Required                           │
│                                      │
│  Description: [________________]     │
│  [________________]                  │
│  [________________]                  │
│                                      │
│  Priority: [High ▼] [Medium] [Low]  │
│                                      │
│  Category: [Work ▼]                 │
│  - Work, Personal, Shopping, Health  │
│  - Other, [+ Custom Category]       │
│                                      │
│  Due Date: [📅 Select Date]         │
│  (Optional)                          │
│                                      │
│  [Cancel]              [Add Task]    │
└──────────────────────────────────────┘
```

**Validation**:
- Title is required (min 1 character)
- Description is optional (max 500 characters)
- Priority defaults to "None" if not selected
- Category defaults to "Other" if not selected
- Due date is optional

**Result**: 
- Task added to top of list
- Auto-save to JSON
- Show success notification
- Close modal

### 5.2 Edit Task
**Trigger**: Click "Edit" button on card or double-click card

**Modal Dialog**: Same as "Add New Task" but pre-filled with existing data

**Changes**:
- Update task in memory
- Auto-save to JSON
- Refresh card display
- Show "Task Updated" notification

### 5.3 Delete Task
**Trigger**: Click "Delete" button on card

**Confirmation Dialog**:
```
┌──────────────────────────────────┐
│  ⚠️ Confirm Delete           [X] │
├──────────────────────────────────┤
│  Are you sure you want to        │
│  delete this task?               │
│                                  │
│  "Task Title Here"               │
│                                  │
│  This action cannot be undone.   │
│                                  │
│  [Cancel]           [Delete]     │
└──────────────────────────────────┘
```

**Result**:
- Remove from memory
- Auto-save to JSON
- Remove card with fade animation
- Show "Task Deleted" notification

### 5.4 Complete/Uncomplete Task
**Trigger**: Click checkbox on card

**Visual Changes**:
- Checked: Green checkmark, strikethrough text, move to bottom
- Unchecked: Normal display, move to position by sort order

**Result**:
- Update completion status
- Auto-save to JSON
- Update statistics
- Animate card movement

### 5.5 Search Functionality
**Trigger**: Type in search box

**Behavior**:
- Real-time filtering (no submit button needed)
- Search in: Title and Description
- Case-insensitive
- Show only matching tasks
- Show "No results found" if empty
- Clear search shows all tasks

### 5.6 Filter Functionality
**Dropdown Options**:
- All Tasks (default)
- Completed Only
- Pending Only
- High Priority
- Medium Priority
- Low Priority
- By Category: Work, Personal, Shopping, Health, Other
- Overdue Tasks
- Due Today
- Due This Week

**Behavior**:
- Combine with search (AND logic)(don't collapes search bar and filter objects)
- Update card display immediately
- Show active filter in header
- Clear filter button appears when filtered

### 5.7 Sort Functionality
**Dropdown Options**:
- Date Created (Newest First) ← default
- Date Created (Oldest First)
- Due Date (Soonest First)
- Due Date (Latest First)
- Priority (High to Low)
- Priority (Low to High)
- Alphabetical (A-Z)
- Alphabetical (Z-A)

**Behavior**:
- Re-order cards immediately
- Maintain filter/search settings
- Remember sort preference in session

### 5.8 Statistics Dashboard (Sidebar)
**Display**:
- 📊 Total Tasks: X
- ✅ Completed: X (Y%)
- ⏳ Pending: X (Y%)
- 🔴 Overdue: X
- 📅 Due Today: X
- 📆 Due This Week: X

**Visual**: 
- Progress bar for completion percentage
- Color-coded numbers
- Update in real-time

### 5.9 Category Management (Sidebar)
**Display**:
- List all categories with task counts
- Click category to filter
- Active category highlighted

**Features**:
- Add custom categories from task dialog
- Delete category (reassign tasks to "Other")

### 5.10 Export to CSV
**Trigger**: Click "Export CSV" button in sidebar

**File Name**: `todo_tasks_YYYY-MM-DD.csv`

**CSV Format**:
```
Title,Description,Priority,Category,Due Date,Status,Created Date
"Buy groceries","Milk, eggs, bread","High","Shopping","2025-10-15","Pending","2025-10-10"
```

**Result**:
- Save to user's Downloads folder
- Show "Exported successfully" notification
- Include all tasks (even completed)

### 5.11 Clear All Tasks
**Trigger**: Click "Clear All" button in sidebar

**Confirmation**:
```
⚠️ Delete ALL tasks?
This will permanently delete all XX tasks.
This action CANNOT be undone.

[Cancel] [Delete All Tasks]
```

**Result**:
- Clear all tasks from memory
- Save empty JSON
- Show empty state message
- Update statistics

## 6. Data Structure

### 6.1 JSON File Format (`tasks.json`)
```json
{
  "tasks": [
    {
      "id": "uuid-string",
      "title": "Task title",
      "description": "Task description",
      "priority": "high",
      "category": "Work",
      "due_date": "2025-10-15",
      "completed": false,
      "created_date": "2025-10-10T14:30:00",
      "completed_date": null
    }
  ],
  "categories": [
    "Work", "Personal", "Shopping", "Health", "Other"
  ],
  "settings": {
    "last_sort": "date_created_desc",
    "theme": "light"
  }
}
```

### 6.2 Task Object Structure
```python
{
    'id': str,                    # UUID
    'title': str,                 # Required, max 100 chars
    'description': str,           # Optional, max 500 chars
    'priority': str,              # 'high', 'medium', 'low', 'none'
    'category': str,              # Category name
    'due_date': str | None,       # ISO format YYYY-MM-DD or None
    'completed': bool,            # True/False
    'created_date': str,          # ISO datetime
    'completed_date': str | None  # ISO datetime or None
}
```

## 7. File Operations

### 7.1 Auto-Save Strategy
- Save after every change (add, edit, delete, complete)
- No manual "Save" button needed
- Use try-except to handle file errors
- Show error notification if save fails

### 7.2 Load on Startup
- Check if `tasks.json` exists
- If yes: Load and parse JSON
- If no: Create new empty file with default structure
- Handle corrupt JSON gracefully (backup and create new)

### 7.3 Error Handling
- **File not found**: Create new file
- **Permission denied**: Show error, use temp location
- **Corrupt JSON**: Create backup, start fresh
- **Disk full**: Warn user, prevent data loss

## 8. Interactions & Behavior

### 8.1 Keyboard Shortcuts
- **Ctrl+N**: New Task
- **Ctrl+F**: Focus Search
- **Ctrl+E**: Export CSV
- **Delete**: Delete selected task (with confirmation)
- **Enter**: Submit dialog form
- **Esc**: Close dialog/clear search

### 8.2 Mouse Interactions
- **Single Click Card**: Select card (highlight)
- **Double Click Card**: Edit task
- **Hover Card**: Show elevation effect
- **Right Click Card**: Show context menu (Edit, Delete, Duplicate)
- **Drag Card**: (Optional) Re-order tasks

### 8.3 Animations
- **Card Add**: Fade in from top
- **Card Delete**: Fade out and collapse
- **Complete**: Smooth strikethrough animation
- **Filter Change**: Fade out old, fade in new
- **Sort**: Smooth re-ordering

### 8.4 Notifications
- **Position**: Bottom right corner
- **Duration**: 3 seconds
- **Types**:
  - Success (green): Task added, updated, completed
  - Error (red): Save failed, validation error
  - Info (blue): Exported, filtered
  - Warning (orange): Overdue tasks

## 9. Code Structure Requirements

### 9.1 Class Architecture
```python
class TodoManager:
    """Main application class"""
    def __init__()
    def create_ui()
    def setup_layout()
    def create_header()
    def create_sidebar()
    def create_main_area()
    
class TaskCard:
    """Individual task card widget"""
    def __init__(task_data)
    def render()
    def on_complete()
    def on_edit()
    def on_delete()

class TaskDialog:
    """Add/Edit task modal"""
    def __init__(mode, task_data=None)
    def validate()
    def save()

class DataManager:
    """Handle JSON file operations"""
    def load_tasks()
    def save_tasks()
    def add_task(task)
    def update_task(task_id, data)
    def delete_task(task_id)
    def get_statistics()
    def export_csv()

class FilterManager:
    """Handle search, filter, sort"""
    def search(query)
    def filter_by(criteria)
    def sort_by(method)
    def get_filtered_tasks()
```

### 9.2 File Structure
```
todo-manager/
├── todo_app.py           # Main application
├── todo_spec.md          # This specification
├── tasks.json            # Data file (auto-created)
├── README.md            # Usage instructions
└── requirements.txt     # Dependencies
```

### 9.3 Code Quality
- Type hints for all functions
- Docstrings for classes and methods
- Try-except blocks for file operations
- Input validation for all user inputs
- Comments for complex logic
- Follow PEP 8 style guide
- Maximum line length: 100 characters

## 10. Validation Rules

### 10.1 Task Title
- Required field
- Min length: 1 character
- Max length: 100 characters
- No leading/trailing whitespace
- Cannot be only spaces

### 10.2 Task Description
- Optional field
- Max length: 500 characters
- Can contain newlines

### 10.3 Due Date
- Optional field
- Must be valid date format
- Can be in the past (for overdue detection)
- Displayed in format: "Oct 15, 2025"

### 10.4 Priority
- Must be one of: 'high', 'medium', 'low', 'none'
- Default: 'none'

### 10.5 Category
- Must exist in categories list
- Allow custom categories
- Min length: 1 character
- Max length: 30 characters

## 11. Testing Checklist

### 11.1 CRUD Operations
- [ ] Add task with all fields
- [ ] Add task with only title (minimal)
- [ ] Edit task and verify changes saved
- [ ] Delete task with confirmation
- [ ] Complete task and verify strikethrough
- [ ] Uncomplete task
- [ ] App remembers tasks after restart

### 11.2 Search & Filter
- [ ] Search finds tasks in title
- [ ] Search finds tasks in description
- [ ] Search is case-insensitive
- [ ] Filter by priority works
- [ ] Filter by category works
- [ ] Filter by completion status works
- [ ] Search + filter work together

### 11.3 Sorting
- [ ] Sort by date created
- [ ] Sort by due date
- [ ] Sort by priority
- [ ] Sort alphabetically
- [ ] Sort maintains search/filter

### 11.4 Data Persistence
- [ ] Tasks save to JSON automatically
- [ ] Tasks load on startup
- [ ] Handles missing file (creates new)
- [ ] Handles corrupt JSON (recovers)
- [ ] No data loss on crash

### 11.5 Statistics
- [ ] Total count updates correctly
- [ ] Completed percentage accurate
- [ ] Overdue count correct
- [ ] Category counts accurate

### 11.6 Export
- [ ] CSV exports successfully
- [ ] CSV contains all tasks
- [ ] CSV format is correct
- [ ] File saves to correct location

### 11.7 UI/UX
- [ ] Cards display correctly
- [ ] Colors match priority
- [ ] Overdue tasks highlighted
- [ ] Responsive to window resize
- [ ] Scroll bars must work
- [ ] Everything must be appear inside window
- [ ] Not even a single object cutted off
- [ ] Notifications appear and disappear
- [ ] Animations are smooth

### 11.8 Edge Cases
- [ ] 0 tasks (empty state)
- [ ] 100+ tasks (performance)
- [ ] Very long task title (truncation)
- [ ] Task with no due date
- [ ] Multiple tasks same name
- [ ] Special characters in title

## 12. Success Criteria

The Todo Manager is complete when:
- ✅ All CRUD operations work flawlessly
- ✅ Data persists correctly in JSON
- ✅ Search, filter, and sort all work
- ✅ Statistics display accurately
- ✅ Professional business UI is polished
- ✅ Color coding is clear and helpful
- ✅ Export to CSV works
- ✅ No crashes or data loss
- ✅ Smooth animations and interactions
- ✅ Easy to use and intuitive

## 13. Future Enhancements (Not in Scope)
- Cloud sync
- Mobile app
- Collaborative tasks
- Recurring tasks
- Task dependencies
- Time tracking
- Pomodoro timer
- Multiple lists/projects
- Task attachments

---

## Implementation Notes

### Priority 1 (Build First):
1. Basic UI layout (header, sidebar, main area)
2. Add/Edit/Delete tasks
3. JSON save/load
4. Display tasks as cards

### Priority 2 (Build Second):
1. Complete/uncomplete functionality
2. Priority and category assignment
3. Color coding
4. Basic statistics

### Priority 3 (Build Third):
1. Search functionality
2. Filter functionality
3. Sort functionality
4. Due date handling

### Priority 4 (Polish):
1. Export CSV
2. Animations
3. Notifications
4. Keyboard shortcuts
5. Error handling improvements