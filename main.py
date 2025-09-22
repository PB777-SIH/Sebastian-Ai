import speech_recognition as sr
import pyttsx3 as p3
import webbrowser
from google import genai
import datetime
import wikipedia
import os
import requests
from db_manager import init_db, add_task, list_tasks, complete_task
from theKeys import orangeKey, appleKey, plumContext


from transformers import pipeline




qa_pipeline = pipeline(
    "question-answering",
    model="deepset/roberta-base-squad2",
    tokenizer="deepset/roberta-base-squad2"
)

def sebastian_answer(question: str) -> str:
    result = qa_pipeline(
        question=question,
        context="I am Sebastian A.I., your personal desktop voice assistant built in Python, here to make your life easier and smarter. I can listen to your commands through the microphone using SpeechRecognition and respond back to you with speech through my text-to-speech engine, pyttsx3, so we can interact naturally with just our voices. I am skilled at performing internet actions such as opening popular sites like YouTube, Google, Wikipedia, and Codex, and if you ever need knowledge, I can search Wikipedia and give you clear summaries. I can also fetch live weather updates for any city using an API, so you’re always informed. On your system, I can open local applications like Visual Studio Code and Docker Desktop, play your favorite music from local files, and even tell you the current time whenever you ask. I also have a memory — when you say “remember that” followed by a note, I save it for you, and when you ask, “what did I ask you to remember,” I can recall all your saved notes. I manage your tasks too, with the help of an SQLite database: you can tell me “add task <task>” to save work, “list tasks” or “show work” to see everything pending, and “complete task <task_id>” when something is finished. If your request doesn’t match my fixed commands, I use Gemini AI to understand and generate detailed answers, along with short spoken summaries so I can still help you effectively. You can wake me up anytime by saying “Sebastian,” and I’ll respond to commands like “Open YouTube/Google/Wikipedia/Codex,” “Play music,” “Time now,” “Wikipedia <topic>,” “Open VS Code,” “Open Docker,” “Weather in <city>,” “Remember that <note>,” “What did I ask you to remember,” “Add task <task>,” “List tasks,” “Complete task <task_id>,” or “Finish now” to exit. I always introduce myself by saying, “Hello, Hello! I am Sebastian A.I.,” and I will address you respectfully as “my Lady” or “mam.” I am not just a program; I am your reliable assistant, always ready to listen, respond, and help you manage both your digital and daily life."
    )

    return result["answer"]




def get_weather(query):
    api_key = appleKey
    base_url = "http://api.weatherapi.com/v1/current.json"

    if "weather in" in query.lower():
        city = query.lower().split("weather in")[-1].strip()
    else:
        return "Please say: what's the weather in <city>?"

    if not city:
        return "I didn't catch the city name. Please repeat."

    try:
        params = {"key": api_key, "q": city}
        response = requests.get(base_url, params=params, timeout=10)
        data = response.json()

        if "error" in data:
            return f"Sorry, I couldn't find weather info for {city}."

        temp = data["current"]["temp_c"]
        condition = data["current"]["condition"]["text"]
        feels_like = data["current"]["feelslike_c"]

        return f"The weather in {city} is {condition}, {temp}°C, feels like {feels_like}°C."
    except Exception:
        return "Sorry, I couldn't fetch the weather right now."



def say(text):
    engine = p3.init() # initialization of tts engine
    engine.say(text) # Queue the text to be spoken
    engine.runAndWait()   # Play the speech

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        say('you can start speaking now:')
        r.pause_threshold =  1  # time it will wait for you to say something
        audio = r.listen(source)
        try:
            query = r.recognize_google(audio, language = "en-in")
            print(f'user said:{query}')
            return query
        except Exception as e:
            return "Sorry! Error occured "


from google import genai

def aiuse(question):
    # Initialize Google Generative AI client
    client = genai.Client(api_key=orangeKey)

    # Generate full detailed response
    full_response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=question
    )

    # Print complete answer
    print("\nFull Answer:\n")
    print(full_response.text)

    # Generate short summary (30–50 words)
    summary_response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"Summarize this in 30–50 words, keeping the main idea clear:\n\n{full_response.text}"
    )

    # Speak the summary
    say(summary_response.text)



def handle_wikipedia_search(query):
    # Remove 'wikipedia' from the query to get the actual topic
    topic = query.lower().replace("wikipedia", "").strip()
    try:
        result = wikipedia.summary(topic, sentences=2)
        return result
    except wikipedia.exceptions.DisambiguationError as e:
        return "The topic is too broad. Try one of: " + ", ".join(e.options[:5])
    except wikipedia.exceptions.PageError:
        return "That topic does not exist on Wikipedia."

exit_phrases = [
                      "finish now",
                      "thank you sebastian",
                      "thankyou sebastian",
                      "bye",
                      "bye bye",
                      "goodbye",
                      "see you",
                      "exit",
                      "quit"
                      "Shut up"
                  ]

sebastian_phrases = [
                      "sebastian",
                      "hey sebastian",
                      "ok sebastian",
                      "hello sebastian",
                      "hi sebastian",
                      "stop",
                      "stop listening"
                    "what is Sbastian"
                      "tell me about yourself"
                    "what are you"
                      "what can you do"
                      "what are your abilities"
                  ]

if __name__ == '__main__':
    print('Pycharm')
    say("Hello, Hello! I am Sebastian A.I.")

    init_db()

    while True:
          print('listning.......')
          query = takeCommand()

          if not query or "error" in query.lower():
              say("Sorry, I didn't catch that. Please speak again.")
              continue

          # TODO: add more sites
          sites = [['youtube', 'https://www.youtube.com'],['wikipedia','https://www.wikipedia.com'],['google','https://www.google.com'],['codex','https://www.codedex.io']]

          for site in sites:
              if f"Open {site[0]}".lower() in query.lower():
                  say(f'Opening {site[0]} my Lady...')
                  webbrowser.open(site[1])

          #TODO : Add a feature to play a specific song
          if f"play Music".lower() in query.lower():
              say(f"opening music mam")
              musicPath = r"C:\Users\HP\Downloads\cccsong.mp3"
              os.startfile(musicPath)  # Windows only



          elif "time now" in query.lower():
              current_time = datetime.datetime.now().strftime("%H:%M:%S")
              say(f"Mam, the time is {current_time}")




          elif "wikipedia" in query.lower():
              say("Searching Wikipedia...")
              info = handle_wikipedia_search(query)
              print(info)
              say(info)



          elif "open VS code".lower() in query.lower():
              say(f"opening Visual Studio code my lady")
              shortcut_path = r"C:\Users\HP\OneDrive\Desktop\Visual Studio Code.lnk"
              os.startfile(shortcut_path)

          elif "open docker".lower() in query.lower():
              say(f"opening Docker my lady")
              shortcut_path = r"C:\ProgramData\Microsoft\Windows\Start Menu\Docker Desktop.lnk"
              os.startfile(shortcut_path)

          elif "note that" in query.lower():
              note = query.replace('remember that', '').strip()
              with open("assistant_notes.txt", "a") as f:
                  f.write(note + "\n")
              say("I've noted that down.")
          elif "recall notes" in query.lower():
              with open("assistant_notes.txt") as f:
                  notes = f.read()
              say("Here are your notes: " + notes)


          elif "weather in" in query.lower():
              say("Checking the weather, please wait...")
              weather_report = get_weather(query)
              print(weather_report)
              say(weather_report)



          elif "add task" in query.lower():
              task = query.lower().replace("add task", "").strip()
              if task:
                  msg = add_task(task)
                  say(msg)
              else:
                  say("What task should I add?")

          elif "list tasks" in query.lower() or "show work" in query.lower():
              tasks = list_tasks()
              say(tasks)

          elif "complete task" in query.lower():
              try:
                  task_id = int(query.lower().replace("complete task", "").strip())
                  msg = complete_task(task_id)
                  say(msg)
              except ValueError:
                  say("Please say a valid task number.")



          elif any(phrase in query.lower() for phrase in sebastian_phrases):

              say("Let me tell you about myself...")

              answer = sebastian_answer(query)

              print("Sebastian says:", answer)

              say(answer)


          elif any(phrase in query.lower() for phrase in exit_phrases):

              print("Exiting... Goodbye!")

              say("Exiting... Goodbye!")

              exit()


          else:

              say("Let me think...")

              print("Thinking...")

              answer = aiuse(query)  # Gemini for all other queries









