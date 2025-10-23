import tkinter as tk
from tkinter import ttk, filedialog, messagebox

class TextEditor(tk.Tk):
    def __init__(self):
        super().__init__()

        # Window setup
        self.title("Tkinter Text Editor - Vetri Technology Solutions")
        self.geometry("800x500")

        # Current file tracking
        self.current_file = None

        # Build UI components
        self.create_menu()
        self.create_toolbar()
        self.create_panes()

    def create_menu(self):
        menubar = tk.Menu(self)

        # ----- File Menu -----
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="New", command=self.new_file)
        file_menu.add_command(label="Open...", command=self.open_file)
        file_menu.add_command(label="Save", command=self.save_file)
        file_menu.add_command(label="Save As...", command=self.save_file_as)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.confirm_exit)
        menubar.add_cascade(label="File", menu=file_menu)

        # ----- Help Menu -----
        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="About", command=self.show_about)
        menubar.add_cascade(label="Help", menu=help_menu)

        self.config(menu=menubar)



    def create_toolbar(self):
        toolbar = tk.Frame(self, bd=1, relief=tk.RAISED)

        new_btn = ttk.Button(toolbar, text="New", command=self.new_file)
        open_btn = ttk.Button(toolbar, text="Open", command=self.open_file)
        save_btn = ttk.Button(toolbar, text="Save", command=self.save_file)
        exit_btn = ttk.Button(toolbar, text="Exit", command=self.confirm_exit)

        for i, btn in enumerate((new_btn, open_btn, save_btn, exit_btn)):
            btn.grid(row=0, column=i, padx=2, pady=2)

        toolbar.pack(side=tk.TOP, fill=tk.X)



    def create_panes(self):
        # Main PanedWindow
        paned = ttk.Panedwindow(self, orient=tk.HORIZONTAL)
        paned.pack(fill=tk.BOTH, expand=True)

        # Left Pane (for toolbar, info, or future widgets)
        left_frame = ttk.Frame(paned, width=150, relief=tk.SUNKEN)
        ttk.Label(left_frame, text="Tools / Info Pane", anchor="center").pack(fill=tk.BOTH, expand=True)

        # Right Pane (Text Editor Area)
        right_frame = ttk.Frame(paned, relief=tk.FLAT)
        self.text_area = tk.Text(right_frame, wrap="word", undo=True)
        scroll = ttk.Scrollbar(right_frame, command=self.text_area.yview)
        self.text_area.configure(yscrollcommand=scroll.set)

        self.text_area.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)

        # Add frames to paned window
        paned.add(left_frame, weight=1)
        paned.add(right_frame, weight=4)


    def new_file(self):
        """Create a new file (clears text area)."""
        if self.confirm_unsaved_changes():
            self.text_area.delete(1.0, tk.END)
            self.current_file = None
            self.title("Untitled - Text Editor")

    def open_file(self):
        """Open a file using file dialog."""
        if not self.confirm_unsaved_changes():
            return
        file_path = filedialog.askopenfilename(
            title="Open File",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if file_path:
            try:
                with open(file_path, "r", encoding="utf-8") as file:
                    content = file.read()
                self.text_area.delete(1.0, tk.END)
                self.text_area.insert(tk.END, content)
                self.current_file = file_path
                self.title(f"{file_path} - Text Editor")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to open file:\n{e}")

    def save_file(self):
        """Save the current file."""
        if self.current_file:
            try:
                with open(self.current_file, "w", encoding="utf-8") as file:
                    file.write(self.text_area.get(1.0, tk.END))
                messagebox.showinfo("Saved", f"File saved:\n{self.current_file}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save file:\n{e}")
        else:
            self.save_file_as()

    def save_file_as(self):
        """Save file with a new name."""
        file_path = filedialog.asksaveasfilename(
            title="Save As",
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if file_path:
            try:
                with open(file_path, "w", encoding="utf-8") as file:
                    file.write(self.text_area.get(1.0, tk.END))
                self.current_file = file_path
                self.title(f"{file_path} - Text Editor")
                messagebox.showinfo("Saved", f"File saved:\n{file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save file:\n{e}")

    def confirm_unsaved_changes(self):
        """Prompt the user if unsaved changes are present."""
        if self.text_area.edit_modified():
            result = messagebox.askyesnocancel("Unsaved Changes", "Save changes before continuing?")
            if result:  # Yes
                self.save_file()
                return True
            elif result is None:  # Cancel
                return False
            else:  # No
                return True
        return True


    def confirm_exit(self):
        """Confirm before closing the application."""
        if self.confirm_unsaved_changes():
            if messagebox.askyesno("Exit", "Are you sure you want to exit?"):
                self.destroy()

    def show_about(self):
        """Display About dialog."""
        messagebox.showinfo(
            "About",
            "Text Editor v1.0\nDeveloped by Vetri Technology Solutions\nPowered by Tkinter"
        )



if __name__ == "__main__":
    app = TextEditor()
    app.mainloop()
