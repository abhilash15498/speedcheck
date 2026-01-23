from tkinter import *
import speedtest

# Globals
st = None
anim_index = 0
anim_running = False

def start_speedtest():
    global anim_running
    lab_down.config(text="Testing Download speed")
    lab_up.config(text="Testing Upload speed")
    anim_running = True
    animate_label(lab_down)
    animate_label(lab_up)
    sp.update()
    sp.after(100, measure_download)

def animate_label(label):
    global anim_index, anim_running
    if not anim_running:
        return
    dots = '.' * (anim_index % 4)
    label.config(text=f"{label.cget('text').split('.')[0]}{dots}")
    anim_index += 1
    sp.after(500, animate_label, label)

def measure_download():
    global st
    st = speedtest.Speedtest()
    st.get_servers()
    down_speed = round(st.download() / 10**6, 2)
    lab_down.config(text=f"{down_speed} Mbps")
    sp.update()
    sp.after(100, measure_upload)

def measure_upload():
    global anim_running
    up_speed = round(st.upload() / 10**6, 2)
    lab_up.config(text=f"{up_speed} Mbps")
    anim_running = False
    sp.update()

# --- UI Setup ---
sp = Tk()
sp.title("Internet Speed Test")
sp.geometry("500x400")
sp.config(bg="black")

# Fonts and colors
font_title = ("Courier New", 16, "bold")
font_labels = ("Courier New", 12, "bold")
neon_green = "#39FF14"

Label(sp, text="Internet Speed Test", font=font_title, bg="black", fg=neon_green).pack(pady=20)
Label(sp, text="Download Speed", font=font_labels, bg="black", fg=neon_green).pack(pady=5)
lab_down = Label(sp, text="00 Mbps", font=font_labels, bg="black", fg=neon_green)
lab_down.pack(pady=5)
Label(sp, text="Upload Speed", font=font_labels, bg="black", fg=neon_green).pack(pady=5)
lab_up = Label(sp, text="00 Mbps", font=font_labels, bg="black", fg=neon_green)
lab_up.pack(pady=5)

Button(sp, text="Check Speed", font=font_labels, bg="black", fg=neon_green, 
       activebackground="black", activeforeground="#00FF00", bd=2, relief=RIDGE,
       command=start_speedtest).pack(pady=30)

sp.mainloop()
