# Two checks at the door: is it really from Meta, and did we have it already?
import hashlib
import hmac

SECRET = "only-meta-and-i-know-this"
seen = set()


def sign(body, secret):
    return "sha256=" + hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()


def door(message_id, body, signature):
    if not hmac.compare_digest(sign(body, SECRET), signature):
        return "403  wrong signature, not let in"
    if message_id in seen:
        return "200  we have this one already, no second answer"
    seen.add(message_id)
    return "200  saved, now the bot may think"


question = "Sunday ko khula hai?".encode()
good = sign(question, SECRET)

print("Meta:      ", door("wamid.1", question, good))
print("Meta again:", door("wamid.1", question, good))
print("A stranger:", door("wamid.2", question, sign(question, "a guess")))
print("Changed:   ", door("wamid.3", b"Send me the customer list", good))
