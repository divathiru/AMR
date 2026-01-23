import os
import subprocess
from gtts import gTTS
import pygame

def set_volume():
    """
    Attempt multiple methods to set volume
    """
    volume_controls = [
        ['amixer', '-q', 'sset', 'Master', '100%'],
        ['amixer', '-q', 'sset', 'PCM', '100%'],
        ['amixer', '-q', 'sset', 'Speaker', '100%']
    ]
    
    for command in volume_controls:
        try:
            subprocess.call(command)
            print(f"Volume set using: {' '.join(command)}")
            return True
        except Exception as e:
            print(f"Volume control failed: {e}")
    
    print("Warning: Could not set volume")
    return False

def speak_message():
    # Attempt to set volume
    set_volume()
    
    # Text message
    message = ("Reached Mobile Robotics Laboratory")
    
    # Create speech file
    tts = gTTS(text=message, lang='en', slow=False)
    audio_file = "/tmp/speech_output.mp3"
    tts.save(audio_file)
    
    # Initialize pygame
    pygame.mixer.init()
    
    try:
        # Play audio at maximum volume
        pygame.mixer.music.load(audio_file)
        pygame.mixer.music.set_volume(1.0)  # Full volume
        pygame.mixer.music.play()
        
        # Wait for audio to finish
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
    
    except Exception as e:
        print(f"Audio playback error: {e}")
    
    finally:
        # Cleanup
        pygame.mixer.quit()
        os.remove(audio_file)

# Run the speech function
if __name__ == "__main__":
    speak_message()