import pyttsx3

def main():
    # Initialize the text-to-speech engine
    engine = pyttsx3.init()
    
    print("Welcome to the Text-to-Speech tool!")
    print("Type 'exit' or 'quit' to stop.")
    
    while True:
        # Take user input from the keyboard
        text = input("\nEnter text to speak: ")
        
        # Check if the user wants to exit
        if text.lower() in ['exit', 'quit']:
            print("Goodbye!")
            break
            
        # Convert the text into speech and queue it to be played
        engine.say(text)
        
        # Play the audio out loud and wait for it to finish
        engine.runAndWait()

if __name__ == "__main__":
    main()
