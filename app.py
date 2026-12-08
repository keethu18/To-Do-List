import tkinter as tk
from tkinter import messagebox
from tkmacosx import Button
root=tk.Tk()
root.title("To-Do List")
root.config(bg="#f4f4f4")
frame=tk.Frame(root,bg="#f4f4f4")
frame.pack(padx=20,pady=20)
label=tk.Label(frame,text="Enter a Task:",font=("Arial",12),bg="#f4f4f4",fg="black")
label.pack(pady=5)
entry=tk.Entry(frame,font=("Arial",12),width=30,borderwidth=2,relief="solid",fg="black",bg="white",highlightthickness=0)
entry.pack(pady=10)
add_button=Button(frame,text="Add Task",font=("Arial",12),bg="#4CAF50",fg="white",relief="solid",width=150,height=30,borderless=1)
add_button.pack(pady=10)
task_frame=tk.Frame(root,bg="#f4f4f4")
task_frame.pack(padx=20,pady=10)
def delete_task(task_widget):
    task_widget.destroy()
def add_task():
    task=entry.get()
    if task!="":
        task_widget =tk.Frame(task_frame,bg="#f4f4f4")
        task_widget.pack(fill="x",pady=5)
        task_label=tk.Label(task_widget,text=task,font=("Arial",12),width=30,anchor="w",bg="#f4f4f4",fg="black")
        task_label.pack(side="left",padx=5)
        delete_button=Button(task_widget,text="Delete",font=("Arial",10),command=lambda: delete_task(task_widget),bg="#FF6347",fg="white",relief="solid",width=70,)
        delete_button.pack(side="left",padx=5)
        entry.delete(0,tk.END)
add_button.config(command=add_task)
menu_bar=tk.Menu(root)
root.config(menu=menu_bar)
file_menu=tk.Menu(menu_bar,tearoff=0)
menu_bar.add_cascade(label="File",menu=file_menu)
file_menu.add_command(label="Exit",command=root.quit)
help_menu=tk.Menu(menu_bar,tearoff=0)
menu_bar.add_cascade(label="Help",menu=help_menu)
def about():
    messagebox.showinfo("About","Simple To-Do List Application")
help_menu.add_command(label="About",command=about)
root.mainloop()



