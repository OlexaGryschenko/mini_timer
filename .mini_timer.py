import tkinter as tk

class MiniTimer:
    # Це "Майстер-будівельник". Він спрацьовує, коли ми пишемо MiniTimer()
    def __init__(self, root):
        # self — це посилання на конкретний екземпляр, який ми створюємо
        self.root = root 
        self.root.title("Мій Таймер")
        
        # Додамо стан (що наш об'єкт знає)
        self.seconds = 0
        
        # Створимо візуальний елемент (напис)
        self.label = tk.Label(root, text="0 сек", font=("Arial", 20))
        self.label.pack()
        
        # Запустимо дію
        self.update_timer()

    # Це метод (що наш об'єкт вміє)
    def update_timer(self):
        self.seconds += 1
        self.label.config(text=f"{self.seconds} сек")
        # Повторити через 1000 мс (1 сек)
        self.root.after(1000, self.update_timer)

# Використання:
window = tk.Tk()
my_timer = MiniTimer(window) # Створюємо об'єкт за нашим кресленням
window.mainloop()
