
import tkinter as tk
reset_display = False

def click(event):
    global reset_display

    current = entry.get()
    button_text = event.widget.cget("text")
    print(current, button_text)
    if button_text == 'C':
        entry.delete(0,tk.END)
        entry.insert(tk.END, '0')
        reset_display = False

root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")
root.configure(bg="#F4F5F7")
root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)

entry = tk.Entry(root, bd=5, font=("Arial", 16), justify="right", width=16, bg="#FFFFFF", fg="#1B1D22")
entry.pack(pady=5)

#Button Frame
btnFrame = tk.Frame(root, bg="#F4F5F7")
btnFrame.pack(padx=10, pady=10)

#Calculator Button
buttons = [['C','(',')','/'],
           ['7','8','9','*'],
           ['4','5','6','-'],
           ['1','2','3','+'],
           ['.','0','%','=']
]

def button_colors(label):
    """Return (background, text) colors for a button label."""
    if label == '=':
        return "#2F6FEB", "#FFFFFF"
    if label in ('C', '⌫'):
        return "#FBE3E1", "#B42318"
    if label in ('/', '*', '-', '+', '%', '(', ')'):
        return "#E3E8F2", "#1F3A73"
    return "#FFFFFF", "#1B1D22"  # digits and '.'

for i in range(len(buttons)):
    for j in range(len(buttons[i])):
        bg, fg = button_colors(buttons[i][j])
        btn = tk.Button(btnFrame, text=buttons[i][j], font=("Arial",16), width=3, height=1, bg=bg, fg=fg)
        btn.columnconfigure(0, weight=3)
        btn.columnconfigure(1, weight=3)
        btn.columnconfigure(2, weight=3)
        btn.columnconfigure(3, weight=1)
        btn.columnconfigure(4, weight=1)
        btn.rowconfigure(1, weight=1)
        btn.grid(row=i, column=j, padx=10, pady=10,sticky='nsew')
        btn.bind("<Button-1>", click)
root.mainloop()