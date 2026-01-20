import tkinter as tk

""" рекурсивний виклик через планувальник"""

class MiniTimer:
    # This is the "Master Builder". It triggers when we write MiniTimer()
    def __init__(self, root):
        # 'self' is a reference to the specific instance we are creating
        self.root = root 
        self.root.title("My Timer")
        
        # Adding state (what our object knows)
        self.seconds = 0
        
        # Creating a visual element (label)
        self.label = tk.Label(root, text="0 sec", font=("Arial", 20))
        self.label.pack()
        
        # Start the action
        self.update_timer()

    # This is a method (what our object can do)
    def update_timer(self):
        if self.seconds < 8:
            self.seconds += 1
            self.label.config(text=f"{self.seconds} sec")
            # Repeat after 1000 ms (1 sec)
            self.root.after(1000, self.update_timer)
        else:
            # 3. Якщо 600 сек пройшло, self.root.after не викликається.
            # Ланцюжок переривається, таймер зупиняється.
            self.label.config(text="Час вийшов!")
    

# Usage:
window = tk.Tk()
my_timer = MiniTimer(window) # Creating an object based on our blueprint
window.mainloop()
