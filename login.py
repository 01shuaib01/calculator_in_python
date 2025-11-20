from tkinter import *
import pyttsx3

def login_window(master, correct_password):
    """ 
    Creates a login window. If password is correct, it shows the main app (master).
    """
    master.withdraw()  # Hideing the main app until login

    pw_window = Toplevel()
    pw_window.title("Login")
    pw_window.geometry("300x120")
    pw_window.resizable(0, 0)
    pw_window.configure(bg="#111")

    Label(pw_window, text="Enter Password:", bg="#111", fg="#fff", font=("Arial", 12)).pack(pady=5)
    password_var = StringVar()
    Entry(pw_window, textvariable=password_var, show="*", font=("Arial", 12)).pack(pady=5)
    msg_label = Label(pw_window, text="", bg="#111", fg="#fff")
    msg_label.pack()

    def check_password():
        if password_var.get() == correct_password:
            pyttsx3.speak("Access Granted")
            pw_window.destroy()
            master.deiconify()
        else:
            pyttsx3.speak("Incorrect Password. Try again")
            msg_label.config(text="Incorrect password!", fg="red")
            password_var.set("")

    Button(pw_window, text="Submit", command=check_password, font=("Arial", 12)).pack(pady=5)
        