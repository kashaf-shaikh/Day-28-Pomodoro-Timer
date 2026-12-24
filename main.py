from math import floor
from tkinter import *
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
timer = None
# ---------------------------- TIMER RESET ------------------------------- # 
def reset_timer():
    window.after_cancel(timer)
    canvas.itemconfig(my_timer,text="00:00")
    my_text.config(text="Timer")
    checkmarks.config(text="")

    global  reps
    reps = 0


# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    global reps
    reps +=1

    work_sec = WORK_MIN * 60
    short_break_sec = SHORT_BREAK_MIN * 60
    long_break_sec = LONG_BREAK_MIN * 60

    if reps % 8 ==0:
        count_down(long_break_sec)
        my_text.config(text="Break", fg=RED, relief="flat", font=(FONT_NAME, 40, "bold"), justify="center",highlightthickness=0, bg=YELLOW)
    elif reps % 2 == 0:
        count_down(short_break_sec)
        my_text.config(text="Break", fg=PINK, relief="flat", font=(FONT_NAME, 40, "bold"), justify="center",highlightthickness=0, bg=YELLOW)

    else:
        count_down(work_sec)
        my_text.config(text="Work", fg=GREEN, relief="flat", font=(FONT_NAME, 40, "bold"), justify="center",highlightthickness=0, bg=YELLOW)



# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def count_down(count):

    count_min = floor(count / 60)
    count_sec = count % 60
    if count_sec < 10:
        count_sec = f"0{count_sec}"

    canvas.itemconfig(my_timer,text=f"{count_min}:{count_sec}")
    if count > 0:
        global timer
        timer = window.after(1000,count_down,count -1)
    else:
        start_timer()
        marks = ""
        work_session = floor(reps/2)
        for _ in range(work_session):
            marks += "✔"
        checkmarks.config(text=marks)

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Pomodoro")
window.config(padx=100,pady=50,bg=YELLOW)

canvas = Canvas(width=200,height=224,bg=YELLOW,highlightthickness=0)
tomato_image = PhotoImage(file="tomato.png")
canvas.create_image(100,112,image=tomato_image)
canvas.grid(row=1,column=1)

my_timer = canvas.create_text(100,130,fill="white",font=(FONT_NAME,35,"bold"),text="00:00")
canvas.grid(row=1,column=1)


#Timer Label
my_text = Label(text="Timer",fg=GREEN,relief="flat",font=(FONT_NAME,40,"bold"),justify="center",highlightthickness=0,bg=YELLOW)
my_text.grid(row=0,column=1)

#Start Button.
start_button = Button(text="Start",command=start_timer)
start_button.grid(row=2,column=0)

#Reset Button.
reset_button = Button(text="Reset",command=reset_timer)
reset_button.grid(row=2,column=2)

#CheckMark label.
checkmarks = Label(fg=GREEN, bg=YELLOW, highlightthickness=0)
checkmarks.grid(row=3, column=1)






window.mainloop()