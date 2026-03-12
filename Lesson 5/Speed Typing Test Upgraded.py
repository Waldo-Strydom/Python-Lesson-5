import tkinter as tk
import random
time_passed = 0
# change
high_score = ""
# change
running = False
word = ""

def get_word():
    word_list = {
        "programming":["javascript","python","cobol","rust","java"],
        "ide":["visual studio code","pycharm","vim","android studio"],
        "concepts":["variable","list","tuple","dictionary","function","error","debugging"]
    }

    cat = random.randint(1,len(word_list))
    
    if cat==1:
        cat = word_list["programming"]
    elif cat==2:
        cat = word_list["ide"]
    else:
        cat = word_list["concepts"]

    word = random.randint(0,len(cat)-1)
    word = cat[word]
    
    return word

def update_timer():
    # change global
    global time_passed, word, high_score
    word_input = entry.get()
    if running and word!=word_input:
        time_passed += 1
        time_out.config(text=f"Time: {time_passed}")
        root.after(1000, update_timer)
    else:
        if high_score=="":
            high_score = time_passed
            # change
        else:
            if time_passed<=high_score:
                high_score= time_passed
        score_out.config(text=f"High score: {high_score}")
# change
def start(event):
    global running, time_passed, word

    word = get_word()
    
    word_out.config(text=word)

    time_passed = 0
     
    running = True
    update_timer()

root = tk.Tk()
root.title("Speed Typing Test")
root.configure(bg="#5d057a")

screen_w = 500
screen_h = 500

root.geometry(f"{screen_w}x{screen_h}")

heading = tk.Label(root, text="Typing Speed Test", font=("Arial", 16, "bold"))
heading.place(relx=0.5, rely=0.05, anchor="center")


word_out = tk.Label(root, text="Word Here", font=("Arial", 14, "bold"))
word_out.place(relx=0.5, rely=0.15, anchor="center")

entry = tk.Entry(root)
entry.place(relx=0.5, rely=0.25, anchor="center")

info = tk.Label(root, text="Press Alt+a to start", font=("Arial", 14, "bold"))
info.place(relx=0.5, rely=0.35, anchor="center")

time_out = tk.Label(root, text="Time", font=("Arial", 14, "bold"))
time_out.place(relx=0.5, rely=0.45, anchor="center")

# Score out
score_out = tk.Label(root, text="High score: 0", font=("Arial", 14, "bold"))
score_out.place(relx=0.5, rely=0.55, anchor="center")
# Score out
root.bind("<Alt-a>", start)


root.mainloop()