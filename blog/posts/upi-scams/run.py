from urllib.parse import parse_qs, urlsplit

# The text inside a QR code. Change the amount or the message, then run it again.
text = "upi://pay?pa=refund.desk@example&pn=Refund%20Department&am=4999&tn=Scan%20to%20receive%20your%20refund"

link = urlsplit(text)
part = {key: values[0] for key, values in parse_qs(link.query).items()}

if link.scheme != "upi":
    print("This is not a payment code.")
elif link.netloc == "mandate":
    print("STOP: it asks for permission to take money later.")
else:
    print("You will PAY Rs", part.get("am", "(you type the amount)"))
    print("The money goes to:", part["pa"])
    print("Name in the code: ", part.get("pn", "-"), " <- anyone can write this")
    print("Message:          ", part.get("tn", "-"), " <- and this")
