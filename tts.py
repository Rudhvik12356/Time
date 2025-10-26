from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox
from gtts import gTTS
import os

screen = Tk()
screen.config(background = "red")
screen.geometry("700x700")
screen.title("Listboxes")

audio = gTTS(input("Enter your text here"), lang = "te")
audio.save("myAudio.mp3")
os.system("myAudio.mp3")