from tkinter import Tk, ttk
from tkinter import messagebox

root = ttk.Tk()
root.title("MCdonelds self-order screen")
root.geometry("1280x720")

def __init__(self, master):
    self.container = Tk.Frame(self.root, img ="adam-bartoszewicz-vdkyWisomns-unsplash.jpg")
    self.container.pack(side="top", fill="both", expand=True)

        # Initialize screens
        
    self.screens = {}
    self.create_welcome_screen()
    self.create_menu_screen()
    self.create_summary_screen()

        # Start at the welcome screen
    self.show_screen("WelcomeScreen")

def eattype():
    
    self.screens["EatTypeScreen"] = frame1
    frame1 = frame1.grid(row=0, column=0, sticky="nsew")

    button1 = ttk.Button(frame1, text="Dine In", command=lambda: self.show_screen("MenuScreen")))
    button1.pack(row=1,column=0, pady=10)
    
    buttonta = ttk.Button(frame1, text="Take Out", command=lambda: self.show_screen("MenuScreen"))
    buttonta.pack(row=1, column=0, pady=10)
    
    
    