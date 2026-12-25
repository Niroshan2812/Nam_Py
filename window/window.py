import tkinter as tk 
import subprocess
import os
import sys

root = tk.Tk()
root.title("My app")
root.geometry("300x200")

def subprocessFunction():
    subprocess.Popen(["notepad.exe"])

def openFiles():
    # Open file explore
    os.startfile(r"C:\Users\Niroshan\Pictures\Screenshots")
    # opem default site
    os.startfile("https://codecoffeetools.com/")

def runcommand():
    result = subprocess.run(["ipconfig"],capture_output=True, text=True, shell=True)
    print(result.stdout)

def runExistingScript():
    subprocess.Popen([sys.executable, r"D:\Nam_Py\window\sampleScript.py"])

def clicked():
    runExistingScript()

button = tk.Button(root, text="Click me",
                   bg="blue",fg="white", font=("Arial",14),command=clicked)
button.pack(pady=50)

root.mainloop()


