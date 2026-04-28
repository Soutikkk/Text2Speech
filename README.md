# Text2Speech

A simple, beginner-friendly Python script that converts text into speech and plays it out loud. 

## Features
- **Interactive**: Continuously takes user input from the keyboard.
- **Offline**: Uses `pyttsx3`, meaning no internet connection is required.
- **Direct Playback**: Converts text to speech and plays it immediately without needing to save an audio file.

## Prerequisites

Before running the script, ensure you have Python installed. You also need to install the `pyttsx3` library.

```bash
pip install pyttsx3
```

## How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/Soutikkk/Text2Speech.git
   cd Text2Speech
   ```
2. Run the script:
   ```bash
   python text_to_speech.py
   ```
3. Type the text you want to hear and press **Enter**.
4. To exit the program, type `exit` or `quit`.

## Example
```
Welcome to the Text-to-Speech tool!
Type 'exit' or 'quit' to stop.

Enter text to speak: Hello, World!
(Audio plays: "Hello, World!")

Enter text to speak: exit
Goodbye!
```
