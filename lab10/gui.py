from tkinter import *


class Gui:
    def __init__(self, window):
        self.window = window
        
        self.window.title("Lab 10")
        self.window.geometry("240x220")
        
        # Name field
        self.frame_name = Frame(self.window)
        self.label_name = Label(self.frame_name, text='Name')
        self.input_name = Entry(self.frame_name)
        self.label_name.pack(side="left")
        self.input_name.pack(padx=5, side="left")
        self.frame_name.pack(anchor='w', padx=10, pady=5)
        
        # Age field
        self.frame_age = Frame(self.window)
        self.label_age = Label(self.frame_age, text='Age')
        self.input_age = Entry(self.frame_age)
        self.label_age.pack(side="left")
        self.input_age.pack(padx=5, side="left")
        self.frame_age.pack(anchor='w', padx=10, pady=5)
        
        # Status field with radio buttons
        self.frame_status = Frame(self.window)
        self.label_status = Label(self.frame_status, text='Status')
        self.status_var = StringVar()
        self.radio_student = Radiobutton(self.frame_status, text="Student", variable=self.status_var, value="Student")
        self.radio_staff = Radiobutton(self.frame_status, text="Staff", variable=self.status_var, value="Staff")
        self.radio_both = Radiobutton(self.frame_status, text="Both", variable=self.status_var, value="Both")
        
        self.label_status.pack(side="left")
        self.radio_student.pack(side="left", padx=5)
        self.radio_staff.pack(side="left", padx=5)
        self.radio_both.pack(side="left", padx=5)
        self.frame_status.pack(anchor='w', padx=10, pady=5)
        
        # Save button
        self.frame_button = Frame(self.window)
        self.save_button = Button(self.frame_button, text="SAVE", command=self.save_data)
        self.save_button.pack()
        self.frame_button.pack(pady=10)
        
        # Error message
        self.frame_error = Frame(self.window)
        self.error_label = Label(self.frame_error, text="", fg="red")
        self.error_label.pack()
        self.frame_error.pack(pady=5)
        self.window.mainloop()
        
    def save_data(self):
        try:
            # Get and process name (with strip to remove whitespace)
            name = self.input_name.get().strip()
            if not name:
                name = "Anonymous"
                
            # Get and process age
            age_str = self.input_age.get().strip()
            if not age_str:
                self.error_label.config(text="Enter correct age value")
                return
                
            try:
                age = int(age_str)
                if age < 0:
                    self.error_label.config(text="Enter correct age value")
                    return
                age *= 10  # Multiply by 10 as per requirement
            except ValueError:
                self.error_label.config(text="Enter correct age value")
                return
                
            # Get and process status
            status = self.status_var.get()
            if not status:
                status = "NA"
                
            # Save to CSV file
            with open('data.csv', 'a') as file:
                file.write(f"{name},{age},{status}\n")
                
            # Clear inputs and reset focus
            self.input_name.delete(0, END)
            self.input_age.delete(0, END)
            self.status_var.set("")
            self.error_label.config(text="")
            self.input_name.focus()
                
        except Exception as e:
            self.error_label.config(text="An error occurred while saving")