from gtts import gTTS
import subprocess
from tkinter import *
from tkinter import filedialog, messagebox

root = Tk()
root.geometry("500x750")
root.title("Text to Audio Converter")

label = Label(root, text="Text to Audio Converter", justify="center",
              font=("Segoe UI", 28, "bold"))
label.pack(pady=20)

label2 = Label(root, text="Select the text file you want to convert to audio: ", anchor="w")
label2.pack(fill="x", padx=20)

file_pos = Entry(root, width=40)
file_pos.pack(padx=20, pady=10)


def browse_file(event=None):
    filename = filedialog.askopenfilename(title="Select a text file",
                                          filetypes=(("Text files", "*.txt"), ("All files", "*.*")))
    if filename:
        file_pos.delete(0, END)
        file_pos.insert(0, filename)


file_pos.bind("<Button-1>", browse_file)

# Speed control slider
label3 = Label(root, text="Adjust Speed (0.5x - 2.0x):", anchor="w")
label3.pack(fill="x", padx=20, pady=(20, 5))

speed_var = DoubleVar(root)
speed_var.set(1.0)  # default 1.0x

speed_slider = Scale(root, from_=0.5, to=2.0, resolution=0.1,
                     orient=HORIZONTAL, variable=speed_var, length=300)
speed_slider.pack(pady=10)


# Converting to audio function
def convert_file():
    filename = file_pos.get()
    if not filename:
        messagebox.showwarning("No file selected", "Please select a text file first!")
        return
    try:
        # Read the text file
        text = open(filename, 'r', encoding='utf-8').read()

        # Convert text to speech 
        output = gTTS(text=text, lang="en", slow=False)
        output.save('fileoutput.mp3')

        # Apply speed change with ffmpeg
        speed = speed_var.get()
        subprocess.run(["ffmpeg", "-y", "-i", "fileoutput.mp3",
                        "-filter:a", f"atempo={speed}", "fileoutput_speed.mp3"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        # Play audio asynchronously
        subprocess.Popen(["mpg123", "fileoutput_speed.mp3"])

        messagebox.showinfo("Success",
                            f"Audio file created successfully at {speed}x speed!")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {str(e)}")


# Convert button
convert_btn = Button(root, text="Convert to Audio", command=convert_file,
                     font=("Segoe UI", 16), bg="#4caf50", fg="white")
convert_btn.pack(pady=20)

root.mainloop()
