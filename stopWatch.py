from tkinter import *
from tkinter.ttk import *
import time

screen = Tk()
screen.title("Stopwatch")
screen.geometry("700x700")
screen.config(background="red")

hour = StringVar(value='00')
minute = StringVar(value='00')
second = StringVar(value='00')

hourEntry = Entry(screen, width = 3, font="Arial 40 bold", textvariable=hour)
hourEntry.place(x=200, y=200)

minuteEntry = Entry(screen, width=3, font="Arial 40 bold", textvariable=minute)
minuteEntry.place(x=300, y=200)

secondEntry = Entry(screen, width=3, font="Arial 40 bold", textvariable=second)
secondEntry.place(x=400, y=200)

running = False
start_time = 0
elapsed_time = 0

def start_stopwatch():
    global running, start_time
    if not running:
        running = True
        start_time = time.time() - elapsed_time
        update_stopwatch()

def stop_stopwatch():
    global running, elapsed_time
    if running:
        running = False
        elapsed_time = time.time() - start_time

def reset_stopwatch():
    global running, elapsed_time
    running = False
    elapsed_time = 0
    hour.set('00')
    minute.set('00')
    second.set('00')

def update_stopwatch():
    global elapsed_time
    if running:
        elapsed_time = time.time() - start_time
        total_seconds = int(elapsed_time)
        h, rem = divmod(total_seconds, 3600)
        m, s = divmod(rem, 60)
        hour.set(f"{h:02d}")
        minute.set(f"{m:02d}")
        second.set(f"{s:02d}")
        screen.after(1000, update_stopwatch)

Button(screen, text="Start", command=start_stopwatch, width=20).place(x=150, y=500)
Button(screen, text="Stop", command=stop_stopwatch, width=20).place(x=300, y=500)
Button(screen, text="Reset", command=reset_stopwatch, width=20).place(x=450, y=500)

screen.mainloop()