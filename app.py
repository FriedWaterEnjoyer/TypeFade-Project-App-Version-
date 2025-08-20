#|||| Imports ||||#


from tkinter import *


#|||| Constants ||||#


UI_FONT_HEAD = ("Constantia", 37, "italic")
UI_FONT_MAIN = ("Constantia", 20, "italic")
UI_FONT_MAIN_2 = ("Constantia", 12, "italic")
TYPE_FONT = ("Constantia", 12, "italic") # I.e., the font that'll be shown when the user types in the input field.
BG_COLOR = "#EEE2DC"


#|||| Functionality ||||#


da_timer = None # Will store the value returned in window.after() method.

# It's none by default, so that it won't start the timer right away.

def reset_(): # Resetting the Text field after 10 seconds.

    global  da_timer

    da_entry.delete("1.0", "end")

    # The first parameter indicates the starting point of the deletion. (I.e., from which point will start deleting the text).

    # The second one - where will it end. The passed parameter speaks for itself.

    da_timer = None


def calc(event): # "event" argument outputs the information about the keypresses.

    global da_timer

    # To track the time that the user spent not typing.

    if da_timer is not None: # Cancelling the beginning of the timer

        da_window.after_cancel(da_timer)

    if event.char:

        da_timer = da_window.after(10000, reset_)


#|||| UI Setup ||||#


#---- Resolutions ----#

da_window = Tk()

da_canvas = Canvas(width=1280, height=720, background=BG_COLOR) # Or just HD.

da_window.title("TypeFade")

da_window.config(background=BG_COLOR)

da_canvas.pack()

#---- Window Widgets ----#

da_text = StringVar() # Creating a (basically empty) variable in order to store the text data later on.

main_label = Label(text="TypeFade", font=UI_FONT_HEAD, background=BG_COLOR)

paragraph = Label(text="Perfect for writers who need pressure, not procrastination.", font=UI_FONT_MAIN, background=BG_COLOR)

paragraph_2 = Label(text="Don't stop typing, or else your text will disappear in 10 seconds.", font=UI_FONT_MAIN_2, background=BG_COLOR)

da_entry = Text(font=TYPE_FONT, background=BG_COLOR, width=100)

da_entry.bind("<KeyPress>", calc)

#---- Widgets's Placements----#

main_label.place(x=560, y=50)

paragraph.place(x=330, y=130)

paragraph_2.place(x=450, y=175)

da_entry.place(x=200, y=220, height=440)



da_window.mainloop()

# YUIPEEEE :3
