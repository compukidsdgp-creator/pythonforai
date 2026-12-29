"""Jarvis with hands. Copy hands.py, sounds.py and this file into the folder of the first Jarvis project. Then start this file:

    python jarvis_with_hands.py            talk to it
    python jarvis_with_hands.py --type     type instead of talking"""
import ears
import hands
import jarvis

ears.WORDS += " " + ", ".join(hands.APPS) + " खोलो। फ़ाइल खोलो। फ़ोल्डर खोलो। गाना चलाओ। गाना बंद करो। रिज़्यूमे, बिल, रिपोर्ट।"      # words that Whisper should expect
first = jarvis.answer
jarvis.answer = lambda question: hands.do(question) or first(question)      # the hands get the first look

if __name__ == "__main__":
    jarvis.main()
