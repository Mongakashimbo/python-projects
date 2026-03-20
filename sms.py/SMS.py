import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from dataclasses import dataclass
from typing import Optional, Dict, List
import hashlib

# ========== DATA STRUCTURES IMPLEMENTATION ==========

@dataclass
class Student:
    """Student record class"""
    student_id: str
    name: str
    program: str
    year: int
    
    def __str__(self):
        return f"{self.student_id} | {self.name} | {self.program} | Year {self.year}"

# 1. LINKED LIST IMPLEMENTATION
class Node:
    """Node class for Linked List"""
    def __init__(self, student: Student):
        self.student = student
        self.next = None
        self.prev = None

class DoublyLinkedList:
    """Doubly Linked List to store all students"""
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
    
    def add_student(self, student: Student):
        """Add student to the end of the list"""
        new_node = Node(student)
        
        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1
    
    def remove_student(self, student_id: str) -> Optional[Student]:
        """Remove student by ID and return the removed student"""
        current = self.head
        
        while current:
            if current.student.student_id == student_id:
                # Remove node
                if current.prev:
                    current.prev.next = current.next
                else:
                    self.head = current.next
                
                if current.next:
                    current.next.prev = current.prev
                else:
                    self.tail = current.prev
                
                self.size -= 1
                return current.student
            current = current.next
        return None
    
    def get_all_students(self) -> List[Student]:
        """Return list of all students"""
        students = []
        current = self.head
        while current:
            students.append(current.student)
            current = current.next
        return students
    
    def update_student(self, student_id: str, name: str, program: str, year: int) -> bool:
        """Update student information"""
        current = self.head
        while current:
            if current.student.student_id == student_id:
                current.student.name = name
                current.student.program = program
                current.student.year = year
                return True
            current = current.next
        return False

# 2. HASH TABLE IMPLEMENTATION
class HashTable:
    """Hash Table for O(1) student search by ID"""
    def __init__(self, size=100):
        self.size = size
        self.table: Dict[int, Student] = {}
    
    def _hash(self, key: str) -> int:
        """Simple hash function"""
        return int(hashlib.md5(key.encode()).hexdigest(), 16) % self.size
    
    def insert(self, student: Student):
        """Insert student into hash table"""
        hash_key = self._hash(student.student_id)
        self.table[hash_key] = student
    
    def get(self, student_id: str) -> Optional[Student]:
        """Get student by ID"""
        hash_key = self._hash(student_id)
        return self.table.get(hash_key)
    
    def remove(self, student_id: str) -> bool:
        """Remove student from hash table"""
        hash_key = self._hash(student_id)
        if hash_key in self.table:
            del self.table[hash_key]
            return True
        return False
    
    def update(self, student: Student):
        """Update student in hash table"""
        self.insert(student)  # Overwrites existing

# 3. STACK IMPLEMENTATION (for undo functionality)
class Stack:
    """Stack implementation for undo operations"""
    def __init__(self):
        self.items = []
    
    def push(self, item):
        self.items.append(item)
    
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None
    
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return None
    
    def is_empty(self):
        return len(self.items) == 0
    
    def size(self):
        return len(self.items)

# ========== MAIN APPLICATION ==========

class StudentManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Record Management System")
        self.root.geometry("900x600")
        
        # Initialize data structures
        self.student_list = DoublyLinkedList()  # Linked List for dynamic storage
        self.student_hash = HashTable()          # Hash Table for fast search
        self.undo_stack = Stack()                 # Stack for undo functionality
        
        # Setup GUI
        self.setup_gui()
        
        # Load sample data for demonstration
        self.load_sample_data()
    
    def setup_gui(self):
        """Setup the main GUI layout"""
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title
        title_label = ttk.Label(main_frame, text="STUDENT RECORD MANAGEMENT SYSTEM", 
                                font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=2, pady=10)
        
        # Left panel - Input Form
        input_frame = ttk.LabelFrame(main_frame, text="Student Information", padding="10")
        input_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5)
        
        # Form fields
        ttk.Label(input_frame, text="Student ID:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.id_entry = ttk.Entry(input_frame, width=20)
        self.id_entry.grid(row=0, column=1, pady=5)
        
        ttk.Label(input_frame, text="Name:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.name_entry = ttk.Entry(input_frame, width=20)
        self.name_entry.grid(row=1, column=1, pady=5)
        
        ttk.Label(input_frame, text="Program:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.program_entry = ttk.Entry(input_frame, width=20)
        self.program_entry.grid(row=2, column=1, pady=5)
        
        ttk.Label(input_frame, text="Year:").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.year_combo = ttk.Combobox(input_frame, values=[1, 2, 3, 4], width=18)
        self.year_combo.grid(row=3, column=1, pady=5)
        self.year_combo.set(1)
        
        # Buttons
        button_frame = ttk.Frame(input_frame)
        button_frame.grid(row=4, column=0, columnspan=2, pady=20)
        
        ttk.Button(button_frame, text="Add Student", command=self.add_student).grid(row=0, column=0, padx=5)
        ttk.Button(button_frame, text="Update Student", command=self.update_student).grid(row=0, column=1, padx=5)
        ttk.Button(button_frame, text="Delete Student", command=self.delete_student).grid(row=1, column=0, padx=5, pady=5)
        ttk.Button(button_frame, text="Search Student", command=self.search_student).grid(row=1, column=1, padx=5, pady=5)
        ttk.Button(button_frame, text="Undo Delete", command=self.undo_delete).grid(row=2, column=0, columnspan=2, pady=5)
        
        # Data Structure Justification
        justify_frame = ttk.LabelFrame(main_frame, text="Data Structures Used", padding="10")
        justify_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), padx=5, pady=10)
        
        justifications = [
            "• Linked List: Dynamic storage - easy insertion/deletion without resizing",
            "• Hash Table: O(1) search by Student ID - instant student lookup",
            "• Stack: Undo functionality - stores deleted records for recovery"
        ]
        
        for i, text in enumerate(justifications):
            ttk.Label(justify_frame, text=text).grid(row=i, column=0, sticky=tk.W)
        
        # Right panel - Student List
        list_frame = ttk.LabelFrame(main_frame, text="Student Records", padding="10")
        list_frame.grid(row=1, column=1, rowspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5)
        
        # Treeview for displaying students
        columns = ('ID', 'Name', 'Program', 'Year')
        self.tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=20)
        
        # Define headings
        self.tree.heading('ID', text='Student ID')
        self.tree.heading('Name', text='Name')
        self.tree.heading('Program', text='Program')
        self.tree.heading('Year', text='Year')
        
        # Set column widths
        self.tree.column('ID', width=100)
        self.tree.column('Name', width=150)
        self.tree.column('Program', width=150)
        self.tree.column('Year', width=50)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Pack tree and scrollbar
        self.tree.grid(row=0, column=0)
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Refresh button
        ttk.Button(list_frame, text="Refresh List", command=self.display_all_students).grid(row=1, column=0, pady=10)
        
        # Bind tree selection
        self.tree.bind('<<TreeviewSelect>>', self.on_student_select)
    
    def load_sample_data(self):
        """Load sample students for demonstration"""
        sample_students = [
            Student("S001", "BILGA MONGA", "Computer Science", 2),
            Student("S002", "MONGA KASHIMBO", "Information Technology", 3)
        ]
        
        for student in sample_students:
            self.student_list.add_student(student)
            self.student_hash.insert(student)
        
        self.display_all_students()
    
    def add_student(self):
        """Add a new student record"""
        # Get values from entries
        student_id = self.id_entry.get().strip()
        name = self.name_entry.get().strip()
        program = self.program_entry.get().strip()
        
        try:
            year = int(self.year_combo.get())
        except ValueError:
            messagebox.showerror("Error", "Please select a valid year")
            return
        
        # Validate inputs
        if not all([student_id, name, program]):
            messagebox.showerror("Error", "All fields are required!")
            return
        
        # Check if student already exists
        if self.student_hash.get(student_id):
            messagebox.showerror("Error", f"Student with ID {student_id} already exists!")
            return
        
        # Create new student
        new_student = Student(student_id, name, program, year)
        
        # Add to both data structures
        self.student_list.add_student(new_student)
        self.student_hash.insert(new_student)
        
        # Clear entries
        self.clear_entries()
        
        # Refresh display
        self.display_all_students()
        messagebox.showinfo("Success", "Student added successfully!")
    
    def search_student(self):
        """Search student by ID (using Hash Table for O(1) search)"""
        student_id = simpledialog.askstring("Search Student", "Enter Student ID:")
        
        if student_id:
            # Using Hash Table for fast search
            student = self.student_hash.get(student_id)
            
            if student:
                # Display student details
                details = f"ID: {student.student_id}\nName: {student.name}\nProgram: {student.program}\nYear: {student.year}"
                messagebox.showinfo("Student Found", details)
                
                # Highlight in treeview
                self.highlight_student(student_id)
            else:
                messagebox.showerror("Not Found", f"No student found with ID: {student_id}")
    
    def update_student(self):
        """Update selected student's information"""
        selected = self.tree.selection()
        
        if not selected:
            messagebox.showerror("Error", "Please select a student to update")
            return
        
        # Get student ID from selected item
        item = self.tree.item(selected[0])
        student_id = item['values'][0]
        
        # Get current student
        student = self.student_hash.get(student_id)
        
        if student:
            # Create update dialog
            update_window = tk.Toplevel(self.root)
            update_window.title("Update Student")
            update_window.geometry("300x250")
            
            ttk.Label(update_window, text="Update Student Information", font=('Arial', 12, 'bold')).pack(pady=10)
            
            # Name
            ttk.Label(update_window, text="Name:").pack()
            name_entry = ttk.Entry(update_window, width=30)
            name_entry.insert(0, student.name)
            name_entry.pack(pady=5)
            
            # Program
            ttk.Label(update_window, text="Program:").pack()
            program_entry = ttk.Entry(update_window, width=30)
            program_entry.insert(0, student.program)
            program_entry.pack(pady=5)
            
            # Year
            ttk.Label(update_window, text="Year:").pack()
            year_combo = ttk.Combobox(update_window, values=[1, 2, 3, 4], width=27)
            year_combo.set(student.year)
            year_combo.pack(pady=5)
            
            def save_update():
                # Update student in both structures
                new_name = name_entry.get().strip()
                new_program = program_entry.get().strip()
                new_year = int(year_combo.get())
                
                if self.student_list.update_student(student_id, new_name, new_program, new_year):
                    student.name = new_name
                    student.program = new_program
                    student.year = new_year
                    self.student_hash.update(student)
                    
                    self.display_all_students()
                    update_window.destroy()
                    messagebox.showinfo("Success", "Student updated successfully!")
            
            ttk.Button(update_window, text="Save Changes", command=save_update).pack(pady=20)
    
    def delete_student(self):
        """Delete selected student"""
        selected = self.tree.selection()
        
        if not selected:
            messagebox.showerror("Error", "Please select a student to delete")
            return
        
        # Confirm deletion
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this student?"):
            item = self.tree.item(selected[0])
            student_id = item['values'][0]
            
            # Get student before deletion (for undo)
            student = self.student_hash.get(student_id)
            
            if student:
                # Remove from both structures
                self.student_list.remove_student(student_id)
                self.student_hash.remove(student_id)
                
                # Push to undo stack
                self.undo_stack.push(student)
                
                # Refresh display
                self.display_all_students()
                messagebox.showinfo("Success", "Student deleted successfully!")
    
    def undo_delete(self):
        """Undo last delete operation (using Stack)"""
        last_deleted = self.undo_stack.pop()
        
        if last_deleted:
            # Re-add the student
            self.student_list.add_student(last_deleted)
            self.student_hash.insert(last_deleted)
            
            self.display_all_students()
            messagebox.showinfo("Undo Successful", f"Restored: {last_deleted.name}")
        else:
            messagebox.showinfo("Undo Unavailable", "No deleted records to undo")
    
    def display_all_students(self):
        """Display all students in treeview"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Get all students from linked list
        students = self.student_list.get_all_students()
        
        # Add to treeview
        for student in students:
            self.tree.insert('', tk.END, values=(student.student_id, student.name, 
                                                student.program, student.year))
    
    def on_student_select(self, event):
        """Handle student selection in treeview"""
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])
            values = item['values']
            
            # Fill form with selected student's data
            self.id_entry.delete(0, tk.END)
            self.id_entry.insert(0, values[0])
            self.name_entry.delete(0, tk.END)
            self.name_entry.insert(0, values[1])
            self.program_entry.delete(0, tk.END)
            self.program_entry.insert(0, values[2])
            self.year_combo.set(values[3])
    
    def highlight_student(self, student_id):
        """Highlight a specific student in the treeview"""
        for item in self.tree.get_children():
            if self.tree.item(item)['values'][0] == student_id:
                self.tree.selection_set(item)
                self.tree.see(item)
                break
    
    def clear_entries(self):
        """Clear all input fields"""
        self.id_entry.delete(0, tk.END)
        self.name_entry.delete(0, tk.END)
        self.program_entry.delete(0, tk.END)
        self.year_combo.set(1)

# ========== MAIN PROGRAM ==========

def main():
    root = tk.Tk()
    app = StudentManagementSystem(root)
    root.mainloop()

if __name__ == "__main__":
    main()