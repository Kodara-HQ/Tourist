import tkinter as tk
from datetime import datetime
from dateutil.relativedelta import relativedelta

def parse_date(date_str):
    formats = [
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d %H:%M",
        "%Y-%m-%d",
        "%m/%d/%Y %H:%M:%S",
        "%m/%d/%Y %H:%M",
        "%m/%d/%Y",
        "%Y/%m/%d %H:%M:%S",
        "%Y/%m/%d %H:%M",
        "%Y/%m/%d",
    ]
    for fmt in formats:
        try:
            return datetime.strptime(date_str, fmt)
        except ValueError:
            continue
    return None

def update_time_left():
    try:
        end_date = parse_date(entry.get())
        if not end_date:
            label.config(text="Invalid date format.")
        else:
            now = datetime.now()
            if end_date < now:
                time_left_str = "Employment has already ended."
            else:
                diff = relativedelta(end_date, now)
                parts = []
                if diff.months > 0:
                    parts.append(f"{diff.months}M")
                if diff.days > 0:
                    parts.append(f"{diff.days}D")
                if diff.hours > 0:
                    parts.append(f"{diff.hours}H")
                if diff.minutes > 0:
                    parts.append(f"{diff.minutes}m")
                if diff.seconds > 0 or not parts:
                    parts.append(f"{diff.seconds}s")
                time_left_str = ":".join(parts)
            label.config(text=time_left_str)
    except Exception as e:
        label.config(text="Invalid date format.")
    global timer_id
    timer_id = root.after(1000, update_time_left)

def start_countdown():
    global timer_id
    if timer_id is not None:
        root.after_cancel(timer_id)
    entry.pack_forget()
    start_button.pack_forget()
    prompt_label.pack_forget()
    heading_label1.pack(side="top", pady=(10, 0))
    heading_label2.pack(side="top", pady=(0, 10))
    label.pack(expand=True, fill="both")
    update_time_left()

timer_id = None

root = tk.Tk()
root.title("Employee Time Left")
root.geometry("320x150")
root.resizable(False, False)
root.configure(bg="#0B1E8A")

# Position the window at the bottom right corner of the screen
root.update_idletasks()
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
window_width = 320
window_height = 150
x = screen_width - window_width - 10  # 10px from right edge
y = screen_height - window_height - 50  # 50px from bottom edge (taskbar safe)
root.geometry(f"{window_width}x{window_height}+{x}+{y}")

prompt_label = tk.Label(root, text="Enter End Date (Flexible Formats):", font=("Segoe UI", 10), bg="#0B1E8A", fg="white")
prompt_label.pack(pady=(10, 1))
entry = tk.Entry(root, width=20, font=("Segoe UI", 10), bg="white", fg="#0B1E8A")
entry.pack()
entry.insert(0, "2025-08-31 23:59:00")

start_button = tk.Button(root, text="Start", command=start_countdown, font=("Segoe UI", 10, "bold"), bg="#357ab8", fg="white", activebackground="#145574", relief="flat", bd=0, padx=10, pady=3, cursor="hand2")
start_button.pack(pady=6)

# Add two heading labels for separate lines
heading_label1 = tk.Label(root, text="Dear Employee,", font=("Segoe UI", 12, "bold"), fg="white", bg="#0B1E8A", anchor="center", justify="center")
heading_label2 = tk.Label(root, text="This is your time left in the company", font=("Segoe UI", 11), fg="white", bg="#0B1E8A", anchor="center", justify="center")
label = tk.Label(root, text="", font=("Segoe UI", 18, "bold"), fg="white", bg="#0B1E8A", bd=0, anchor="center", justify="center")
# label will be packed after Start

# Automatically start countdown and hide input widgets
root.after(100, start_countdown)

root.mainloop() 