# Text to Audio Converter

A simple GUI application that converts text files (`.txt`) into audio (`.mp3`) using Python and **gTTS**.  
Perfect for quickly turning text documents into spoken audio.

---

## Features
- Select a text file and convert it to speech.
- Adjust playback speed (0.5x - 2.0x).
- Plays audio automatically after conversion.
- Easy-to-use GUI with Tkinter.
- Cross-platform (requires `ffmpeg` and `mpg123` for audio playback).

---

## Installation

1. **Clone the repository**:
```bash
git clone https://github.com/yourusername/proj4.git
cd proj4

2. **Make Virtual Environment**
```bash
python3 -m venv venv
source venv/bin/activate

3. **Install dependencies:**:
```bash
pip install gTTS
pip install psycopg2-binary
sudo apt install mpg123
sudo apt install ffmpeg

1. **Run The Application**:
```bash
python text_to_audio.py

