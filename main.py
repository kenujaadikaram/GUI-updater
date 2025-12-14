import subprocess
import time
import os

time.sleep(1)


subprocess.run('figlet Welcome to BTFTT', shell=True)


import tkinter as tk
import webbrowser
import random
from PIL import Image, ImageTk
import getpass
import time

width = 1920
height = 1080
RAN = random.randint(0, 1)
root = tk.Tk()
root.title("BTFTT terminal intergrated  file manager and updater ")
root.geometry(f"{width}x{height}")
cdir ='/home/kenu/Desktop/py'
lsn=1
lsarr = list(range(1, 10001))
backd='/home/kenu/Desktop/py'
x=''




def f1():
    print("Button 1 clicked")
    print("Button 3 clicked")
    sudo=textbox.get()
    

    cmd = f"mkdir"+' '+sudo
    subprocess.run(cmd, shell=True)
    textbox.insert(0, "")

def f2():
    print("Button 2 clicked")
    sudo=textbox.get()
    

    cmd = f"rmdir"+' '+sudo
    subprocess.run(cmd, shell=True)
    cmd = f"rm"+' '+sudo
    subprocess.run(cmd, shell=True)
    textbox.insert(0, "")

def f3():
    import tkinter as tk
    import subprocess
    import tkinter as tk



    lsb = tk.Message(root, font=("Arial", 16),bg="black", fg="white")
    lsb.place(x=100, y=250)
    print("Button 3 clicked")
    sudo = textbox.get()
    
    try:
        cmd = f"echo {sudo} | sudo -S apt update && sudo -S apt upgrade -y"
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        output = result.stdout + result.stderr
        
        # Update lsb widget with the output
        lsb.config(text=output)
        
        print(output)
        textbox.delete(0, tk.END)
    except Exception as e:
        print(f"Error: {e}")

def f4():
    print("Button 4 clicked")
    sudo=textbox.get()
    cmd = f"touch"+' '+sudo
    subprocess.run(cmd, shell=True)
    textbox.insert(0, "")

def f5():
    global cdir
    global backd
    global x
    print("Button 5 clicked")
    sudo=textbox.get()
    if sudo == 'home':
      os.chdir(os.path.expanduser("~"))
      cdir='/home'
    else:
      print(x)
      backd=x
      x=cdir
      cdir=x+'/'+sudo
      os.chdir(cdir)
      
    textbox.insert(0, "")  
    print(cdir)
    
    ls()


def bdir():
      global backd
      global cdir
      os.chdir(os.path.expanduser("~"))
      cdir='/home'
      os.chdir(backd)
      cdir=backd  
      ls()

def ls():


    lines = os.popen('ls -l').readlines()
    lsb = tk.Message(root, text=lines, font=("Arial", 16),bg="black", fg="white")
    lsb.place(x=1100, y=250)
    

if RAN == 0:
    bg_image = Image.open('360_F_695871006_kiJGsslOmA5BOEk9ET9QDYgNrfevMEoz.jpg').resize((width, height))
else:
    bg_image = Image.open('abstract-purple-wavy-background-free-vector.jpg').resize((width, height))


bg_photo = ImageTk.PhotoImage(bg_image)

bg_label = tk.Label(root, image=bg_photo)
bg_label.image = bg_photo  
bg_label.pack(fill=tk.BOTH, expand=True)


logo_o = Image.open('logo.png').resize((100, 200))
logo = ImageTk.PhotoImage(logo_o)



logo_label = tk.Label(root, image=logo)
logo_label.image = logo  
logo_label.place(x=1827, y=830)  


settings = Image.open('settings.png').resize((50, 50))
settings = ImageTk.PhotoImage(settings)

textbox = tk.Entry(root, width=70 ,bg="black", fg="aqua", font=('Arial', 14))
textbox.pack(pady=10)
textbox.place(x=1208, y=0)
textbox.insert(0, "Enter your information here 1)folder name 2)file name 3)password 4)directory")



settingsl = tk.Button(root, image=settings ,command=f1)  
settingsl.place(x=100, y=100) 

settingsl2 = tk.Button(root, image=settings,command=f2)
settingsl2.place(x=450, y=100) 

settingsl3 = tk.Button(root, image=settings,command=f3)
settingsl3.place(x=800, y=100) 

settingsl4 = tk.Button(root, image=settings,command=f4)
settingsl4.place(x=1150, y=100) 

settingsl5 = tk.Button(root, image=settings,command=f5)
settingsl5.place(x=1500, y=100)

settingsl6 = tk.Button(root, image=settings,command=bdir)
settingsl6.place(x=1500, y=170)


context = tk.Label(bg_label, text="BTFTT linux mint control pannel", font=('italic', 20), height=1, width=30)
  
context.place(x=0, y=0)

watermark = tk.Label( text="Made by BTFTT for the community", font=('italic', 15), height=1, width=30)
if RAN == 0:
    watermark.config(fg='blue',bg="#AFE4F1")
    context.config(fg='aqua', bg='black')
    textbox.config(fg='aqua', bg='black')
else:
    watermark.config(fg='purple',bg="#B3A4DD")
    context.config(fg='purple', bg='white')
    textbox.config(fg='purple', bg='white')
    
watermark.place(x=10, y=1000)

t1 = tk.Message(root, text="Folder maker                 ", width=500, font=("Arial", 16),bg="black", fg="white")
t2 = tk.Message(root, text="File or Folder remover   ", width=500, font=("Arial", 16),bg="black", fg="white")
t3 = tk.Message(root, text="Updater                         ", width=500, font=("Arial", 16),bg="black", fg="white")
t4 = tk.Message(root, text="pescific file maker(eg.txt)", width=500, font=("Arial", 16),bg="black", fg="white")
t5 = tk.Message(root, text="Directory changer(cd)", width=500, font=("Arial", 16),bg="black", fg="white")
t6 = tk.Message(root, text="Back                           ", width=500, font=("Arial", 16),bg="black", fg="white")
t1.place(x=160, y=110)
t2.place(x=510, y=110)
t3.place(x=860, y=110)
t4.place(x=1210, y=110)
t5.place(x=1560, y=110)
t6.place(x=1560, y=170)




root.mainloop()
