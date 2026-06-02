import tkinter
from tkinter import *

window = tkinter.Tk()
window.title("Typing Speed")
window.geometry('800x600')
window.configure(bg = '#1e1e2e')

is_running = False
time_left = 60

sample = 'Learning to type quickly and accurately is a valuable skill. It helps students complete assignments faster and allows professionals to work more efficiently. The key to improvement is consistent practice and focusing on accuracy before speed. With patience and dedication, anyone can become a better typist. Regular practice sessions, even if they are short, can lead to noticeable improvements over time.'

title = Label(text ='Typing Speed Tester', fg = '#cdd6f4', bg = '#1e1e2e', font = ('Helvetica', 28, 'bold'))
title.pack(pady = 20)

prompt = Text(window, width = 70, height = 6, font = ('Helvetica', 13), wrap = 'word', bd = 0, relief = 'flat', bg='#313244', fg='#cdd6f4',
              padx=10, pady=10, spacing2=4)
prompt.insert('1.0', sample)
prompt.config(state = 'disabled')
prompt.pack(pady = 20)

typing_box = Text(window, width = 70, height = 5, font = ('Helvetica', 13), wrap = 'word', bd = 0, relief = 'flat', bg = '#313244', fg='#cdd6f4',
                  insertbackground='white', padx=10, pady=10)
typing_box.pack(pady = 30)
typing_box.focus()

stats = Frame(window, bg='#1e1e2e')
stats.pack(pady = 20)

timer = Label(stats, text = 'Time Left: 60', font = ('Helvetica', 13), fg='#89b4fa', bg='#1e1e2e')
timer.pack(side = 'left', padx = 40)

wpm = Label(stats, text = 'WPM: 0', font = ('Helvetica', 13), fg='#a6e3a1', bg='#1e1e2e')
wpm.pack(side = 'left', padx = 40)

accuracy = Label(stats, text = 'Accuracy: 0 %', font = ('Helvetica', 13), fg='#f38ba8', bg='#1e1e2e')
accuracy.pack(side = 'left', padx = 40)

def restart():
    global is_running, time_left
    is_running = False
    time_left = 60

    timer.config(text = 'Time Left: 60')
    wpm.config(text = 'WPM: 0')
    accuracy.config(text = 'Accuracy: 0 %')

    typing_box.config(state = 'normal')
    typing_box.delete('1.0', END)
    typing_box.focus()

    prompt.config(state = 'normal')
    prompt.tag_remove('correct', '1.0', END)
    prompt.tag_remove('incorrect', '1.0', END)
    prompt.config(state = 'disabled')

reset_btn = Button(window, text = 'Restart', font = ('Helvetica', 12), bg='#89b4fa',
                   fg='#1e1e2e', relief='flat', padx=20, pady=6, cursor='hand2', command = restart)
reset_btn.pack(pady = 10)

def start_timer(event):
    global is_running

    if not is_running:
        countdown()
        is_running = True

def countdown():
    global time_left
    timer.config(text = f"Time Left: {time_left}")

    if time_left > 0:
        time_left -= 1
        window.after(1000, countdown)
    else:
        typing_box.config(state = 'disabled')
        user_text = typing_box.get('1.0', END).strip()

        sample_words = sample.split()
        user_words = user_text.split()

        count = len(user_words)
        wpm_value = count
        wpm.config(text = f"WPM: {wpm_value}")

        correct_words = 0
        for a, b in zip(sample_words, user_words):
            if a == b:
                correct_words += 1

        accuracy_percent = (correct_words / len(user_words)) * 100
        accuracy.config(text = f"Accuracy: {accuracy_percent:.1f} %")

def highlight(event):
    user_text = typing_box.get('1.0', END).strip()
    sample_words = sample.split()
    user_words = user_text.split()

    prompt.config(state = 'normal')
    prompt.tag_remove('correct', '1.0', END)
    prompt.tag_remove('incorrect', '1.0', END)

    prompt.tag_config('correct', foreground = 'green')
    prompt.tag_config('incorrect', foreground = 'red')

    start = 0
    for i , user_word in enumerate(user_words):
        word = sample_words[i]
        word_start = sample.find(word, start)
        word_end = word_start + len(word)

        tag = 'correct' if user_word == word else 'incorrect'

        prompt.tag_add(tag, f"1.0+{word_start}c", f"1.0+{word_end}c")
        start = word_end

    prompt.config(state = 'disabled')

typing_box.bind('<Key>', start_timer)
typing_box.bind('<KeyRelease>', highlight)

window.mainloop()