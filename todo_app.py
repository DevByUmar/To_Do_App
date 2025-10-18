"""
Professional Todo List Manager Application
Based on detailed specification in todo_spec.md
"""
import json
import os
import uuid
import csv
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Optional, Any
import customtkinter as ctk
from tkinter import messagebox, filedialog
from tkcalendar import DateEntry


class DataManager:
    """Handle JSON file operations for task persistence"""
    
    def __init__(self, filename: str = "tasks.json"):
        self.filename = filename
        self.default_categories = [
            "Work", "Personal", "Shopping", "Health", "Other"
        ]
        
    def load_tasks(self) -> Dict[str, Any]:
        """Load tasks from JSON file, create default if not exists"""
        try:
            if os.path.exists(self.filename):
                with open(self.filename, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    return data
            else:
                # Create default structure
                default_data = {
                    "tasks": [],
                    "categories": self.default_categories,
                    "settings": {
                        "last_sort": "date_created_desc",
                        "theme": "light"
                    }
                }
                self.save_tasks(default_data)
                return default_data
        except (json.JSONDecodeError, FileNotFoundError):
            # Create backup of corrupted file and start fresh
            if os.path.exists(self.filename):
                backup_name = f"{self.filename}.backup"
                os.rename(self.filename, backup_name)
            
            default_data = {
                "tasks": [],
                "categories": self.default_categories,
                "settings": {
                    "last_sort": "date_created_desc",
                    "theme": "light"
                }
            }
            self.save_tasks(default_data)
            return default_data
    
    def save_tasks(self, data: Dict[str, Any]) -> bool:
        """Save tasks to JSON file with error handling"""
        try:
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error saving tasks: {e}")
            return False
    
    def add_task(self, task: Dict[str, Any]) -> bool:
        """Add a task and save to file"""
        data = self.load_tasks()
        data["tasks"].append(task)
        return self.save_tasks(data)
    
    def update_task(self, task_id: str, updated_data: Dict[str, Any]) -> bool:
        """Update a task and save to file"""
        data = self.load_tasks()
        for i, task in enumerate(data["tasks"]):
            if task["id"] == task_id:
                # Preserve the original created_date
                updated_data["created_date"] = task["created_date"]
                data["tasks"][i] = updated_data
                return self.save_tasks(data)
        return False
    
    def delete_task(self, task_id: str) -> bool:
        """Delete a task and save to file"""
        data = self.load_tasks()
        original_length = len(data["tasks"])
        data["tasks"] = [task for task in data["tasks"] if task["id"] != task_id]
        if len(data["tasks"]) == original_length:
            return False  # Task not found
        return self.save_tasks(data)
    
    def get_statistics(self) -> Dict[str, int]:
        """Calculate and return task statistics"""
        data = self.load_tasks()
        tasks = data["tasks"]
        
        total = len(tasks)
        completed = sum(1 for task in tasks if task["completed"])
        pending = total - completed
        
        # Count overdue tasks (not completed and past due date)
        today = datetime.now().date()
        overdue = 0
        due_today = 0
        due_this_week = 0
        
        for task in tasks:
            if not task["completed"] and task["due_date"]:
                due_date = datetime.strptime(task["due_date"], "%Y-%m-%d").date()
                if due_date < today:
                    overdue += 1
                elif due_date == today:
                    due_today += 1
                elif due_date <= today + timedelta(days=7):
                    due_this_week += 1
        
        # Count by priority
        priority_counts = {"high": 0, "medium": 0, "low": 0, "none": 0}
        for task in tasks:
            priority = task.get("priority", "none")
            if priority in priority_counts:
                priority_counts[priority] += 1
        
        # Count by category
        category_counts = {}
        for task in tasks:
            category = task.get("category", "Other")
            category_counts[category] = category_counts.get(category, 0) + 1
        
        return {
            "total": total,
            "completed": completed,
            "pending": pending,
            "overdue": overdue,
            "due_today": due_today,
            "due_this_week": due_this_week,
            "priority_counts": priority_counts,
            "category_counts": category_counts
        }
    
    def export_to_csv(self, filename: str) -> bool:
        """Export all tasks to CSV file"""
        try:
            data = self.load_tasks()
            tasks = data["tasks"]
            
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = ['Title', 'Description', 'Priority', 'Category', 'Due Date', 'Status', 'Created Date']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                writer.writeheader()
                for task in tasks:
                    writer.writerow({
                        'Title': task['title'],
                        'Description': task['description'],
                        'Priority': task['priority'].title(),
                        'Category': task['category'],
                        'Due Date': task['due_date'] if task['due_date'] else "No Due Date",
                        'Status': "Completed" if task['completed'] else "Pending",
                        'Created Date': task['created_date']
                    })
            return True
        except Exception as e:
            print(f"Error exporting to CSV: {e}")
            return False


class FilterManager:
    """Handle search, filter, and sort operations"""
    
    def __init__(self, data_manager: DataManager):
        self.data_manager = data_manager
    
    def get_all_tasks(self) -> List[Dict[str, Any]]:
        """Get all tasks from data manager"""
        data = self.data_manager.load_tasks()
        return data["tasks"]
    
    def search(self, query: str) -> List[Dict[str, Any]]:
        """Search tasks by title or description"""
        all_tasks = self.get_all_tasks()
        if not query:
            return all_tasks
        
        query = query.lower()
        return [
            task for task in all_tasks
            if query in task["title"].lower() or 
            query in task["description"].lower()
        ]
    
    def filter_by(self, criteria: Dict[str, str]) -> List[Dict[str, Any]]:
        """Filter tasks by various criteria"""
        all_tasks = self.get_all_tasks()
        
        # Apply completion filter
        if criteria.get("status") == "completed":
            all_tasks = [task for task in all_tasks if task["completed"]]
        elif criteria.get("status") == "pending":
            all_tasks = [task for task in all_tasks if not task["completed"]]
        
        # Apply priority filter
        if criteria.get("priority"):
            all_tasks = [task for task in all_tasks if task["priority"] == criteria["priority"]]
        
        # Apply category filter
        if criteria.get("category"):
            all_tasks = [task for task in all_tasks if task["category"] == criteria["category"]]
        
        # Apply date filters
        today = datetime.now().date()
        
        if criteria.get("date_filter") == "overdue":
            all_tasks = [
                task for task in all_tasks
                if not task["completed"] and 
                task["due_date"] and 
                datetime.strptime(task["due_date"], "%Y-%m-%d").date() < today
            ]
        elif criteria.get("date_filter") == "due_today":
            all_tasks = [
                task for task in all_tasks
                if not task["completed"] and 
                task["due_date"] and 
                datetime.strptime(task["due_date"], "%Y-%m-%d").date() == today
            ]
        elif criteria.get("date_filter") == "due_this_week":
            next_week = today + timedelta(days=7)
            all_tasks = [
                task for task in all_tasks
                if not task["completed"] and 
                task["due_date"] and 
                today <= datetime.strptime(task["due_date"], "%Y-%m-%d").date() <= next_week
            ]
        
        return all_tasks
    
    def sort_by(self, tasks: List[Dict[str, Any]], method: str) -> List[Dict[str, Any]]:
        """Sort tasks by specified method"""
        if method == "date_created_desc":
            return sorted(tasks, key=lambda x: x["created_date"], reverse=True)
        elif method == "date_created_asc":
            return sorted(tasks, key=lambda x: x["created_date"])
        elif method == "due_date_asc":
            def due_date_key(task):
                if task["due_date"]:
                    return datetime.strptime(task["due_date"], "%Y-%m-%d").date()
                else:
                    return datetime.max.date()  # Put tasks without due date at the end
            return sorted(tasks, key=due_date_key)
        elif method == "due_date_desc":
            def due_date_key(task):
                if task["due_date"]:
                    return datetime.strptime(task["due_date"], "%Y-%m-%d").date()
                else:
                    return datetime.min.date()  # Put tasks without due date at the end
            return sorted(tasks, key=due_date_key, reverse=True)
        elif method == "priority_desc":
            priority_order = {"high": 4, "medium": 3, "low": 2, "none": 1}
            return sorted(tasks, key=lambda x: priority_order.get(x["priority"], 0), reverse=True)
        elif method == "priority_asc":
            priority_order = {"high": 1, "medium": 2, "low": 3, "none": 4}
            return sorted(tasks, key=lambda x: priority_order.get(x["priority"], 0))
        elif method == "title_asc":
            return sorted(tasks, key=lambda x: x["title"].lower())
        elif method == "title_desc":
            return sorted(tasks, key=lambda x: x["title"].lower(), reverse=True)
        else:
            return tasks
    
    def get_filtered_tasks(self, search_query: str = "", 
                          filter_criteria: Dict[str, str] = None,
                          sort_method: str = "date_created_desc") -> List[Dict[str, Any]]:
        """Get tasks with search, filter, and sort applied"""
        if filter_criteria is None:
            filter_criteria = {}
        
        # Start with search
        tasks = self.search(search_query)
        
        # Apply filters
        tasks = self.filter_by(filter_criteria)
        
        # Apply sort
        tasks = self.sort_by(tasks, sort_method)
        
        return tasks


class TaskDialog(ctk.CTkToplevel):
    """Modal dialog for adding/editing tasks"""
    
    def __init__(self, parent, task_data: Optional[Dict[str, Any]] = None):
        super().__init__(parent)
        
        self.task_data = task_data
        self.result = None
        self.title("Add New Task" if not task_data else "Edit Task")
        self.geometry("500x550")
        self.resizable(False, False)
        
        # Center the dialog
        self.transient(parent)
        self.grab_set()
        
        # Load categories
        self.data_manager = DataManager()
        data = self.data_manager.load_tasks()
        self.categories = data["categories"]
        
        self.setup_ui()
        self.center_window()
        
    def center_window(self):
        """Center the dialog on screen"""
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (self.winfo_width() // 2)
        y = (self.winfo_screenheight() // 2) - (self.winfo_height() // 2)
        self.geometry(f"+{x}+{y}")
    
    def setup_ui(self):
        """Setup the dialog UI"""
        # Configure grid
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(6, weight=1)
        
        # Title
        title_label = ctk.CTkLabel(self, text="Title:", font=ctk.CTkFont(size=14, weight="bold"))
        title_label.grid(row=0, column=0, sticky="w", padx=20, pady=(20, 5))
        
        self.title_entry = ctk.CTkEntry(self, height=40, placeholder_text="Enter task title...")
        self.title_entry.grid(row=1, column=0, sticky="ew", padx=20, pady=(0, 10))
        
        # Description
        desc_label = ctk.CTkLabel(self, text="Description:", font=ctk.CTkFont(size=14, weight="bold"))
        desc_label.grid(row=2, column=0, sticky="w", padx=20, pady=(0, 5))
        
        self.desc_textbox = ctk.CTkTextbox(self, height=100, wrap="word")
        self.desc_textbox.grid(row=3, column=0, sticky="ew", padx=20, pady=(0, 10))
        
        # Priority
        priority_label = ctk.CTkLabel(self, text="Priority:", font=ctk.CTkFont(size=14, weight="bold"))
        priority_label.grid(row=4, column=0, sticky="w", padx=20, pady=(0, 5))
        
        self.priority_var = ctk.StringVar(value="none")
        priority_frame = ctk.CTkFrame(self, fg_color="transparent")
        priority_frame.grid(row=5, column=0, sticky="ew", padx=20, pady=(0, 10))
        
        priorities = [("High", "high"), ("Medium", "medium"), ("Low", "low"), ("None", "none")]
        for i, (text, value) in enumerate(priorities):
            rb = ctk.CTkRadioButton(priority_frame, text=text, variable=self.priority_var, value=value)
            rb.grid(row=0, column=i, padx=5, sticky="w")
        
        # Category
        category_label = ctk.CTkLabel(self, text="Category:", font=ctk.CTkFont(size=14, weight="bold"))
        category_label.grid(row=6, column=0, sticky="w", padx=20, pady=(0, 5))
        
        self.category_var = ctk.StringVar(value="Other")
        self.category_option = ctk.CTkOptionMenu(self, variable=self.category_var, 
                                                 values=self.categories)
        self.category_option.grid(row=7, column=0, sticky="ew", padx=20, pady=(0, 10))
        
        # Due date
        due_date_label = ctk.CTkLabel(self, text="Due Date:", font=ctk.CTkFont(size=14, weight="bold"))
        due_date_label.grid(row=8, column=0, sticky="w", padx=20, pady=(0, 5))
        
        date_frame = ctk.CTkFrame(self, fg_color="transparent")
        date_frame.grid(row=9, column=0, sticky="ew", padx=20, pady=(0, 10))
        date_frame.grid_columnconfigure(0, weight=1)
        
        self.due_date_var = ctk.StringVar(value="")
        self.date_entry = DateEntry(date_frame, width=12, background='gray', 
                                   foreground='white', borderwidth=2,
                                   date_pattern='y-mm-dd')
        self.date_entry.grid(row=0, column=0, sticky="ew", padx=(0, 10))
        
        self.clear_date_btn = ctk.CTkButton(date_frame, text="Clear", width=60, height=28,
                                          command=self.clear_due_date)
        self.clear_date_btn.grid(row=0, column=1)
        
        # Buttons
        button_frame = ctk.CTkFrame(self, fg_color="transparent")
        button_frame.grid(row=10, column=0, sticky="ew", padx=20, pady=20)
        button_frame.grid_columnconfigure((0, 1), weight=1)
        
        self.cancel_btn = ctk.CTkButton(button_frame, text="Cancel", 
                                       command=self.cancel_action,
                                       fg_color="#6c757d")
        self.cancel_btn.grid(row=0, column=0, sticky="ew", padx=(0, 5))
        
        self.submit_btn = ctk.CTkButton(button_frame, text="Add Task" if not self.task_data else "Update Task",
                                       command=self.submit_action)
        self.submit_btn.grid(row=0, column=1, sticky="ew", padx=(5, 0))
        
        # Enter key binding
        self.bind('<Return>', self.submit_action)
        self.bind('<Escape>', self.cancel_action)
        
        # Set initial values if editing
        if self.task_data:
            self.title_entry.insert(0, self.task_data["title"])
            self.desc_textbox.insert("1.0", self.task_data["description"])
            self.priority_var.set(self.task_data["priority"])
            self.category_var.set(self.task_data["category"])
            if self.task_data["due_date"]:
                self.date_entry.set_date(datetime.strptime(self.task_data["due_date"], "%Y-%m-%d").date())
        
        # Focus on title entry
        self.title_entry.focus()
    
    def clear_due_date(self):
        """Clear the due date"""
        self.date_entry.set_date(datetime.now().date())
    
    def validate_input(self) -> bool:
        """Validate user input"""
        title = self.title_entry.get().strip()
        
        if not title:
            messagebox.showerror("Validation Error", "Task title is required!")
            return False
        
        if len(title) > 100:
            messagebox.showerror("Validation Error", "Task title must be 100 characters or less!")
            return False
        
        if len(self.desc_textbox.get("1.0", "end-1c")) > 500:
            messagebox.showerror("Validation Error", "Description must be 500 characters or less!")
            return False
        
        return True
    
    def submit_action(self, event=None):
        """Handle submit button click"""
        if not self.validate_input():
            return
        
        title = self.title_entry.get().strip()
        description = self.desc_textbox.get("1.0", "end-1c").strip()
        priority = self.priority_var.get()
        category = self.category_var.get()
        
        # Get due date
        due_date_str = ""
        if self.date_entry.get_date():
            due_date_str = self.date_entry.get_date().strftime("%Y-%m-%d")
        
        # Prepare task data
        self.result = {
            "id": str(uuid.uuid4()) if not self.task_data else self.task_data["id"],
            "title": title,
            "description": description,
            "priority": priority,
            "category": category,
            "due_date": due_date_str,
            "completed": self.task_data["completed"] if self.task_data else False,
            "created_date": datetime.now().isoformat(),
            "completed_date": self.task_data["completed_date"] if self.task_data else None
        }
        
        self.destroy()
    
    def cancel_action(self, event=None):
        """Handle cancel button click"""
        self.result = None
        self.destroy()


class TaskCard(ctk.CTkFrame):
    """Individual task card widget"""
    
    def __init__(self, parent, task_data: Dict[str, Any], 
                 on_complete_callback, on_edit_callback, on_delete_callback):
        super().__init__(parent)
        
        self.task_data = task_data
        self.on_complete_callback = on_complete_callback
        self.on_edit_callback = on_edit_callback
        self.on_delete_callback = on_delete_callback
        
        self.setup_ui()
        self.update_display()
    
    def setup_ui(self):
        """Setup the card UI"""
        # Configure grid
        self.grid_columnconfigure(1, weight=1)
        
        # Priority color bar (left border)
        self.priority_bar = ctk.CTkFrame(self, width=5)
        self.priority_bar.grid(row=0, column=0, rowspan=3, sticky="ns", padx=(0, 10))
        
        # Checkbox
        self.checkbox = ctk.CTkCheckBox(self, width=24, height=24, text="",
                                       command=self.toggle_completed)
        self.checkbox.grid(row=0, column=1, sticky="nw", padx=(0, 10), pady=(10, 0))
        
        # Title
        self.title_label = ctk.CTkLabel(self, text="", font=ctk.CTkFont(size=16, weight="bold"),
                                        anchor="w", justify="left", wraplength=500)
        self.title_label.grid(row=0, column=1, sticky="w", padx=(34, 0), pady=(10, 5))
        
        # Description preview
        self.desc_label = ctk.CTkLabel(self, text="", anchor="w", justify="left", 
                                       text_color="#6c757d", wraplength=500)
        self.desc_label.grid(row=1, column=1, sticky="w", padx=(34, 0), pady=(0, 5))
        
        # Metadata row
        self.metadata_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.metadata_frame.grid(row=2, column=1, sticky="w", padx=(34, 0), pady=(0, 10))
        
        self.category_label = ctk.CTkLabel(self.metadata_frame, text="", text_color="#6c757d")
        self.category_label.grid(row=0, column=0, sticky="w", padx=(0, 15))
        
        self.due_date_label = ctk.CTkLabel(self.metadata_frame, text="", text_color="#6c757d")
        self.due_date_label.grid(row=0, column=1, sticky="w", padx=(0, 15))
        
        self.priority_text_label = ctk.CTkLabel(self.metadata_frame, text="", text_color="#6c757d")
        self.priority_text_label.grid(row=0, column=2, sticky="w", padx=(0, 15))
        
        # Buttons frame
        self.buttons_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.buttons_frame.grid(row=0, column=2, rowspan=3, sticky="ne", padx=15, pady=10)
        
        self.edit_btn = ctk.CTkButton(self.buttons_frame, text="Edit", width=60, height=24,
                                     command=self.edit_task)
        self.edit_btn.grid(row=0, column=0, padx=(0, 5))
        
        self.delete_btn = ctk.CTkButton(self.buttons_frame, text="Delete", width=60, height=24,
                                       command=self.delete_task, fg_color="#dc3545")
        self.delete_btn.grid(row=0, column=1)
        
        # Double-click to edit
        self.bind("<Double-Button-1>", lambda e: self.edit_task())
        self.title_label.bind("<Double-Button-1>", lambda e: self.edit_task())
        self.desc_label.bind("<Double-Button-1>", lambda e: self.edit_task())
        self.category_label.bind("<Double-Button-1>", lambda e: self.edit_task())
        self.due_date_label.bind("<Double-Button-1>", lambda e: self.edit_task())
        self.priority_text_label.bind("<Double-Button-1>", lambda e: self.edit_task())
    
    def get_priority_color(self, priority: str) -> str:
        """Get color for priority"""
        colors = {
            "high": "#dc3545",    # Red
            "medium": "#fd7e14",  # Orange
            "low": "#0d6efd",     # Blue
            "none": "#6c757d"     # Gray
        }
        return colors.get(priority, "#6c757d")
    
    def get_category_color(self, category: str) -> str:
        """Get color for category"""
        colors = {
            "Work": "#0d6efd",      # Blue
            "Personal": "#198754",  # Green
            "Shopping": "#6f42c1",  # Purple
            "Health": "#d63384",    # Pink
            "Other": "#6c757d"      # Gray
        }
        return colors.get(category, "#6c757d")
    
    def update_display(self):
        """Update the card display with task data"""
        # Update priority color bar
        priority_color = self.get_priority_color(self.task_data["priority"])
        self.priority_bar.configure(fg_color=priority_color)
        
        # Update checkbox state
        self.checkbox.select() if self.task_data["completed"] else self.checkbox.deselect()
        
        # Update title
        title_text = self.task_data["title"]
        if self.task_data["completed"]:
            title_text = f"✓ {title_text}"
        self.title_label.configure(text=title_text)
        
        # Apply strikethrough if completed
        if self.task_data["completed"]:
            font = ctk.CTkFont(size=16, weight="bold", underline=True)
        else:
            font = ctk.CTkFont(size=16, weight="bold", underline=False)
        self.title_label.configure(font=font)
        
        # Update description preview
        desc = self.task_data["description"][:100] + "..." if len(self.task_data["description"]) > 100 else self.task_data["description"]
        self.desc_label.configure(text=desc if desc else "No description")
        
        # Update category
        category_text = f"🏷️ {self.task_data['category']}"
        self.category_label.configure(text=category_text, 
                                      text_color=self.get_category_color(self.task_data["category"]))
        
        # Update due date
        if self.task_data["due_date"]:
            due_date = datetime.strptime(self.task_data["due_date"], "%Y-%m-%d")
            due_date_text = due_date.strftime("%b %d, %Y")
            
            # Check if due date has passed
            today = datetime.now().date()
            due_date_obj = due_date.date()
            
            if due_date_obj < today and not self.task_data["completed"]:
                self.due_date_label.configure(text=f"📅 {due_date_text} (Overdue)", text_color="#dc3545")
            elif due_date_obj == today and not self.task_data["completed"]:
                self.due_date_label.configure(text=f"📅 {due_date_text} (Today)", text_color="#fd7e14")
            else:
                self.due_date_label.configure(text=f"📅 {due_date_text}", text_color="#6c757d")
        else:
            self.due_date_label.configure(text="📅 No due date", text_color="#6c757d")
        
        # Update priority text
        priority_emoji = {"high": "🔴", "medium": "🟠", "low": "🔵", "none": "⚪"}
        priority_text = f"🎯 {self.task_data['priority'].title()} {priority_emoji.get(self.task_data['priority'], '⚪')}"
        self.priority_text_label.configure(text=priority_text, text_color=priority_color)
    
    def toggle_completed(self):
        """Toggle task completion status"""
        self.on_complete_callback(self.task_data["id"], not self.task_data["completed"])
    
    def edit_task(self):
        """Edit the task"""
        self.on_edit_callback(self.task_data)
    
    def delete_task(self):
        """Delete the task"""
        self.on_delete_callback(self.task_data["id"])


class TodoManager:
    """Main application class"""
    
    def __init__(self):
        # Initialize managers
        self.data_manager = DataManager()
        self.filter_manager = FilterManager(self.data_manager)
        
        # Initialize main window
        self.root = ctk.CTk()
        self.root.title("Professional Todo Manager")
        self.root.geometry("1000x700")
        self.root.minsize(800, 600)
        
        # Configure colors
        self.colors = {
            "background": "#f8f9fa",
            "card_bg": "#ffffff",
            "primary": "#0d6efd",
            "text_primary": "#212529",
            "text_secondary": "#6c757d",
            "border": "#dee2e6",
            "hover": "#e9ecef",
            "button_primary": "#0d6efd",
            "button_success": "#198754",
            "button_danger": "#dc3545",
            "button_warning": "#fd7e14"
        }
        
        # Current filter and sort settings
        self.current_search = ""
        self.current_filter = {}
        self.current_sort = "date_created_desc"
        
        # Create UI
        self.create_ui()
        self.load_tasks()
        
        # Bind keyboard shortcuts
        self.root.bind('<Control-n>', self.open_new_task_dialog)
        self.root.bind('<Control-f>', lambda e: self.search_entry.focus())
        self.root.bind('<Control-e>', self.export_to_csv)
    
    def create_ui(self):
        """Create the main UI"""
        # Configure main window
        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_rowconfigure(1, weight=1)
        
        # Header
        self.create_header()
        
        # Sidebar
        self.create_sidebar()
        
        # Main content area
        self.create_main_area()
    
    def create_header(self):
        """Create the header section"""
        header_frame = ctk.CTkFrame(self.root, height=100, fg_color=self.colors["background"])
        header_frame.grid(row=0, column=0, columnspan=2, sticky="ew", padx=10, pady=(10, 5))
        header_frame.grid_columnconfigure(3, weight=1)
        
        # New task button
        self.new_task_btn = ctk.CTkButton(header_frame, text="+ New Task", 
                                         width=120, height=40,
                                         command=self.open_new_task_dialog)
        self.new_task_btn.grid(row=0, column=0, padx=(10, 10), pady=20, sticky="w")
        
        # Search box
        self.search_entry = ctk.CTkEntry(header_frame, width=250, height=40,
                                        placeholder_text="Search tasks...")
        self.search_entry.grid(row=0, column=1, padx=(0, 10), pady=20, sticky="w")
        self.search_entry.bind('<KeyRelease>', self.on_search_change)
        
        # Filter dropdown
        self.filter_var = ctk.StringVar(value="All Tasks")
        self.filter_options = [
            "All Tasks", "Completed Only", "Pending Only", 
            "High Priority", "Medium Priority", "Low Priority",
            "Work", "Personal", "Shopping", "Health", "Other",
            "Overdue Tasks", "Due Today", "Due This Week"
        ]
        self.filter_dropdown = ctk.CTkOptionMenu(header_frame, 
                                               variable=self.filter_var,
                                               values=self.filter_options,
                                               command=self.on_filter_change,
                                               width=120, height=40)
        self.filter_dropdown.grid(row=0, column=2, padx=(0, 10), pady=20, sticky="w")
        
        # Sort dropdown
        self.sort_var = ctk.StringVar(value="Date Created (Newest)")
        self.sort_options = [
            "Date Created (Newest First)", 
            "Date Created (Oldest First)",
            "Due Date (Soonest First)",
            "Due Date (Latest First)",
            "Priority (High to Low)",
            "Priority (Low to High)",
            "Alphabetical (A-Z)",
            "Alphabetical (Z-A)"
        ]
        self.sort_dropdown = ctk.CTkOptionMenu(header_frame,
                                             variable=self.sort_var,
                                             values=self.sort_options,
                                             command=self.on_sort_change,
                                             width=180, height=40)
        self.sort_dropdown.grid(row=0, column=3, padx=(0, 10), pady=20, sticky="w")
        
        # Statistics bar
        self.stats_label = ctk.CTkLabel(header_frame, text="Total: 0 | Completed: 0 | Pending: 0",
                                       text_color=self.colors["text_secondary"])
        self.stats_label.grid(row=0, column=4, padx=(0, 10), pady=20, sticky="e")
    
    def create_sidebar(self):
        """Create the sidebar with statistics and categories"""
        sidebar_frame = ctk.CTkFrame(self.root, width=220, fg_color=self.colors["background"])
        sidebar_frame.grid(row=1, column=0, sticky="nsew", padx=(10, 5), pady=5)
        sidebar_frame.grid_rowconfigure(4, weight=1)
        
        # Statistics section
        stats_label = ctk.CTkLabel(sidebar_frame, text="📊 Statistics", 
                                  font=ctk.CTkFont(size=14, weight="bold"),
                                  text_color="#000000")
        stats_label.grid(row=0, column=0, sticky="w", padx=15, pady=(15, 5))
        
        self.stats_frame = ctk.CTkFrame(sidebar_frame, fg_color="transparent")
        self.stats_frame.grid(row=1, column=0, sticky="ew", padx=15, pady=5)
        
        self.total_tasks_label = ctk.CTkLabel(self.stats_frame, text="Total Tasks: 0", text_color="#000000")
        self.total_tasks_label.grid(row=0, column=0, sticky="w", padx=5)
        
        self.completed_tasks_label = ctk.CTkLabel(self.stats_frame, text="Completed: 0", text_color="#000000")
        self.completed_tasks_label.grid(row=1, column=0, sticky="w", padx=5)
        
        self.pending_tasks_label = ctk.CTkLabel(self.stats_frame, text="Pending: 0", text_color="#000000")
        self.pending_tasks_label.grid(row=2, column=0, sticky="w", padx=5)
        
        self.overdue_tasks_label = ctk.CTkLabel(self.stats_frame, text="Overdue: 0", text_color="#000000")
        self.overdue_tasks_label.grid(row=3, column=0, sticky="w", padx=5)
        
        # Categories section
        categories_label = ctk.CTkLabel(sidebar_frame, text="📁 Categories", 
                                      font=ctk.CTkFont(size=14, weight="bold"),
                                      text_color="#000000")
        categories_label.grid(row=2, column=0, sticky="w", padx=15, pady=(15, 5))
        
        self.categories_frame = ctk.CTkScrollableFrame(sidebar_frame, fg_color="transparent")
        self.categories_frame.grid(row=3, column=0, sticky="nsew", padx=15, pady=5)
        
        # Priorities section
        priorities_label = ctk.CTkLabel(sidebar_frame, text="🎯 Priorities", 
                                      font=ctk.CTkFont(size=14, weight="bold"),
                                      text_color="#000000")
        priorities_label.grid(row=4, column=0, sticky="w", padx=15, pady=(15, 5))
        
        self.priorities_frame = ctk.CTkFrame(sidebar_frame, fg_color="transparent")
        self.priorities_frame.grid(row=5, column=0, sticky="ew", padx=15, pady=5)
        
        self.high_priority_label = ctk.CTkLabel(self.priorities_frame, text="High: 0", text_color="#000000")
        self.high_priority_label.grid(row=0, column=0, sticky="w", padx=5)
        
        self.medium_priority_label = ctk.CTkLabel(self.priorities_frame, text="Medium: 0", text_color="#000000")
        self.medium_priority_label.grid(row=1, column=0, sticky="w", padx=5)
        
        self.low_priority_label = ctk.CTkLabel(self.priorities_frame, text="Low: 0", text_color="#000000")
        self.low_priority_label.grid(row=2, column=0, sticky="w", padx=5)
        
        # Action buttons
        self.export_btn = ctk.CTkButton(sidebar_frame, text="Export CSV", 
                                       command=self.export_to_csv,
                                       fg_color=self.colors["button_success"])
        self.export_btn.grid(row=6, column=0, sticky="ew", padx=15, pady=10)
        
        self.clear_all_btn = ctk.CTkButton(sidebar_frame, text="Clear All", 
                                          command=self.clear_all_tasks,
                                          fg_color=self.colors["button_danger"])
        self.clear_all_btn.grid(row=7, column=0, sticky="ew", padx=15, pady=(0, 10))
    
    def create_main_area(self):
        """Create the main task display area"""
        self.main_frame = ctk.CTkFrame(self.root, fg_color=self.colors["background"])
        self.main_frame.grid(row=1, column=1, sticky="nsew", padx=(5, 10), pady=5)
        self.main_frame.grid_rowconfigure(0, weight=1)
        self.main_frame.grid_columnconfigure(0, weight=1)
        
        # Scrollable frame for tasks
        self.tasks_scroll_frame = ctk.CTkScrollableFrame(self.main_frame, 
                                                        fg_color="transparent")
        self.tasks_scroll_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
    
    def load_tasks(self):
        """Load tasks and update UI"""
        self.refresh_tasks()
        self.update_statistics()
        self.update_categories_list()
    
    def refresh_tasks(self):
        """Refresh the task display"""
        # Clear existing task cards
        for widget in self.tasks_scroll_frame.winfo_children():
            widget.destroy()
        
        # Get filtered tasks
        tasks = self.filter_manager.get_filtered_tasks(
            search_query=self.current_search,
            filter_criteria=self.current_filter,
            sort_method=self.current_sort
        )
        
        # Create task cards
        for task in tasks:
            card = TaskCard(self.tasks_scroll_frame, task,
                           self.toggle_task_completion,
                           self.open_edit_task_dialog,
                           self.delete_task)
            card.pack(fill="x", pady=5, padx=5, expand=True)
        
        # Show empty state if no tasks
        if not tasks:
            empty_label = ctk.CTkLabel(self.tasks_scroll_frame, 
                                      text="No tasks found. Create your first task!",
                                      font=ctk.CTkFont(size=16),
                                      text_color=self.colors["text_secondary"])
            empty_label.pack(pady=50)
    
    def update_statistics(self):
        """Update statistics display"""
        stats = self.data_manager.get_statistics()
        
        self.total_tasks_label.configure(text=f"Total Tasks: {stats['total']}")
        self.completed_tasks_label.configure(text=f"Completed: {stats['completed']}")
        self.pending_tasks_label.configure(text=f"Pending: {stats['pending']}")
        self.overdue_tasks_label.configure(text=f"Overdue: {stats['overdue']}")
        
        self.high_priority_label.configure(text=f"High: {stats['priority_counts']['high']}")
        self.medium_priority_label.configure(text=f"Medium: {stats['priority_counts']['medium']}")
        self.low_priority_label.configure(text=f"Low: {stats['priority_counts']['low']}")
        
        # Update header stats
        self.stats_label.configure(text=f"Total: {stats['total']} | "
                                       f"Completed: {stats['completed']} | "
                                       f"Pending: {stats['pending']}")
    
    def update_categories_list(self):
        """Update the categories list in the sidebar"""
        # Clear existing category labels
        for widget in self.categories_frame.winfo_children():
            widget.destroy()
        
        # Get categories and counts
        stats = self.data_manager.get_statistics()
        
        # Show all available categories with their counts
        data = self.data_manager.load_tasks()
        all_categories = data["categories"]  # This contains all possible categories
        
        for category in all_categories:
            count = stats["category_counts"].get(category, 0)
            # Create a frame for each category
            category_frame = ctk.CTkFrame(self.categories_frame, fg_color="transparent")
            category_frame.pack(fill="x", pady=2)
            
            # Create button that acts as category filter with hover effect
            button = ctk.CTkButton(category_frame, text=f"{category} ({count})",
                                  text_color="#000000", fg_color="transparent",
                                  hover_color=self.colors["hover"],
                                  anchor="w", height=30,
                                  command=lambda cat=category: self.filter_by_category(cat))
            button.pack(fill="x", padx=5, pady=2)
    
    def filter_by_category(self, category: str):
        """Filter tasks by category"""
        self.current_filter = {"category": category}
        self.filter_var.set(category)
        self.refresh_tasks()
    
    def toggle_task_completion(self, task_id: str, completed: bool):
        """Toggle task completion status"""
        # Load task
        data = self.data_manager.load_tasks()
        task = None
        for t in data["tasks"]:
            if t["id"] == task_id:
                task = t
                break
        
        if task:
            # Update completion status
            task["completed"] = completed
            task["completed_date"] = datetime.now().isoformat() if completed else None
            
            # Save
            self.data_manager.update_task(task_id, task)
            
            # Refresh display
            self.refresh_tasks()
            self.update_statistics()
            self.update_categories_list()
    
    def open_new_task_dialog(self, event=None):
        """Open the new task dialog"""
        dialog = TaskDialog(self.root)
        dialog.wait_window()
        
        if dialog.result:
            # Add the new task
            self.data_manager.add_task(dialog.result)
            
            # Refresh display
            self.refresh_tasks()
            self.update_statistics()
            self.update_categories_list()
    
    def open_edit_task_dialog(self, task_data: Dict[str, Any]):
        """Open the edit task dialog"""
        dialog = TaskDialog(self.root, task_data)
        dialog.wait_window()
        
        if dialog.result:
            # Update the task
            self.data_manager.update_task(task_data["id"], dialog.result)
            
            # Refresh display
            self.refresh_tasks()
            self.update_statistics()
            self.update_categories_list()
    
    def delete_task(self, task_id: str):
        """Delete a task with confirmation"""
        # Load task to get title for confirmation
        data = self.data_manager.load_tasks()
        task_title = ""
        for task in data["tasks"]:
            if task["id"] == task_id:
                task_title = task["title"]
                break
        
        # Show confirmation dialog
        result = messagebox.askyesno("Confirm Delete", 
                                    f"Are you sure you want to delete this task?\n\n{task_title}\n\n"
                                    "This action cannot be undone.")
        
        if result:
            # Delete the task
            self.data_manager.delete_task(task_id)
            
            # Refresh display
            self.refresh_tasks()
            self.update_statistics()
            self.update_categories_list()
    
    def on_search_change(self, event=None):
        """Handle search input change"""
        self.current_search = self.search_entry.get()
        self.refresh_tasks()
    
    def on_filter_change(self, choice):
        """Handle filter dropdown change"""
        # Reset to default filter first
        self.current_filter = {}
        
        if choice == "Completed Only":
            self.current_filter["status"] = "completed"
        elif choice == "Pending Only":
            self.current_filter["status"] = "pending"
        elif choice == "High Priority":
            self.current_filter["priority"] = "high"
        elif choice == "Medium Priority":
            self.current_filter["priority"] = "medium"
        elif choice == "Low Priority":
            self.current_filter["priority"] = "low"
        elif choice == "Overdue Tasks":
            self.current_filter["date_filter"] = "overdue"
        elif choice == "Due Today":
            self.current_filter["date_filter"] = "due_today"
        elif choice == "Due This Week":
            self.current_filter["date_filter"] = "due_this_week"
        elif choice in ["Work", "Personal", "Shopping", "Health", "Other"]:
            self.current_filter["category"] = choice
        # For "All Tasks", no filter is applied
        
        self.refresh_tasks()
    
    def on_sort_change(self, choice):
        """Handle sort dropdown change"""
        sort_mapping = {
            "Date Created (Newest First)": "date_created_desc",
            "Date Created (Oldest First)": "date_created_asc",
            "Due Date (Soonest First)": "due_date_asc",
            "Due Date (Latest First)": "due_date_desc",
            "Priority (High to Low)": "priority_desc",
            "Priority (Low to High)": "priority_asc",
            "Alphabetical (A-Z)": "title_asc",
            "Alphabetical (Z-A)": "title_desc"
        }
        
        self.current_sort = sort_mapping.get(choice, "date_created_desc")
        self.refresh_tasks()
    
    def export_to_csv(self, event=None):
        """Export tasks to CSV file"""
        # Ask user for file location
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
            initialfile=f"todo_tasks_{datetime.now().strftime('%Y-%m-%d')}.csv"
        )
        
        if filename:
            success = self.data_manager.export_to_csv(filename)
            if success:
                messagebox.showinfo("Success", "Tasks exported to CSV successfully!")
            else:
                messagebox.showerror("Error", "Failed to export tasks to CSV.")
    
    def clear_all_tasks(self):
        """Clear all tasks with confirmation"""
        data = self.data_manager.load_tasks()
        task_count = len(data["tasks"])
        
        if task_count == 0:
            messagebox.showinfo("Info", "No tasks to clear.")
            return
        
        result = messagebox.askyesno("Confirm Clear All", 
                                    f"This will permanently delete all {task_count} tasks.\n"
                                    "This action CANNOT be undone.\n\n"
                                    "Are you sure you want to continue?")
        
        if result:
            # Clear all tasks
            empty_data = {
                "tasks": [],
                "categories": data["categories"],  # Keep categories
                "settings": data["settings"]
            }
            self.data_manager.save_tasks(empty_data)
            
            # Refresh display
            self.refresh_tasks()
            self.update_statistics()
            self.update_categories_list()
    
    def run(self):
        """Start the application"""
        self.root.mainloop()


if __name__ == "__main__":
    # Set appearance mode to light
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")
    
    # Create and run the application
    app = TodoManager()
    app.run()