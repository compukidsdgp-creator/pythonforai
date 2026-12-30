import mouth
import ears
import face

text = ears.listen()
face.show("You", text)
mouth.say("आपने कहा, " + text)
