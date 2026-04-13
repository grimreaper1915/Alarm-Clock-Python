import time
import datetime
import pygame


def set_alarm(alarm_time):
  try:
      datetime.datetime.strptime(alarm_time, "%H:%M:%S")
  except ValueError:
      print("Invalid time format. Use HH:MM:SS.")
      return
  

  print(f"Alarm set for {alarm_time}")
  sound_file = "Bro Code\\Project Work\\19.Alarm clock\\my_music.mp3"
  is_running = True

  while is_running:
    current_time = datetime.datetime.now().strftime("%H:%M:%S")
    print(current_time)

    if current_time >= alarm_time:
      print("WAKE UP! 😫")

      pygame.mixer.init()
      try:
        pygame.mixer.music.load(sound_file)
      except pygame.error as e:
        print(f"Error loading sound file: {e}")
        return
      
      pygame.mixer.music.play()

      while pygame.mixer.music.get_busy():
        time.sleep(1)
      
      is_running = False

    time.sleep(1)


if __name__ == "__main__":
  alarm_time = input("Enter the alarm time (HH:MM:SS): ")
  set_alarm(alarm_time)