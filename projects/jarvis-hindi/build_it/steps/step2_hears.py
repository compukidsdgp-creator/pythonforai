import mouth
import ears

text = ears.listen()
print("You:", text)
mouth.say("आपने कहा, " + text)
