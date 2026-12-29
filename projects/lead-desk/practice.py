"""30 invented enquiries. The last word is our own answer: what would a shopkeeper call it?"""
LEADS = [
    ("5 cotton kurta chahiye, 20 February ko shaadi hai", "instagram", "hot"),
    ("Need 40 T-shirts with print for college fest next Friday", "website", "hot"),
    ("red silk saree ka order dena hai, aaj delivery ho sakti hai?", "whatsapp", "hot"),
    ("I want to buy 3 school uniforms, size 30, before Monday", "google", "hot"),
    ("Papa ke liye 2 formal shirt size 42, kal shop aa raha hoon lene", "whatsapp", "hot"),
    ("20 aprons for our cafe, please send the bill, we need them this week", "website", "hot"),
    ("Wedding on 2 March, need sherwani and 6 matching pagdi", "instagram", "hot"),
    ("Yeh blue lehenga book kar dijiye, advance kaise bhejun?", "instagram", "hot"),
    ("100 pcs plain dupatta chahiye wholesale, 10 din mein", "google", "hot"),
    ("Please keep the black jacket in size L for me, I will pay today", "shop", "hot"),
    ("cotton saree ka price kya hai?", "instagram", "warm"),
    ("Do you have kids kurta in yellow?", "website", "warm"),
    ("Is this dress available in XL?", "instagram", "warm"),
    ("Kya aap Asansol mein delivery karte ho?", "whatsapp", "warm"),
    ("What is the rate for woollen shawls?", "google", "warm"),
    ("Lehenga ki range batao", "instagram", "warm"),
    ("Can you stitch blouse also? charges?", "shop", "warm"),
    ("Do you give a discount on two sarees?", "website", "warm"),
    ("size chart bhej sakte ho kya", "whatsapp", "warm"),
    ("Which fabric is better for summer, linen or cotton? Looking for shirts", "google", "warm"),
    ("Mujhe job chahiye sales ka, 2 saal experience", "website", "cold"),
    ("We make websites at low cost. Interested?", "website", "cold"),
    ("bas dekh raha tha, abhi kuch nahi chahiye", "instagram", "cold"),
    ("Nice collection!", "instagram", "cold"),
    ("Wrong number sorry", "whatsapp", "cold"),
    ("Do you repair mobile phones?", "google", "cold"),
    ("Your shop needs a loan? Call us today", "website", "cold"),
    ("Agle saal shayad kuch lenge, abhi budget nahi hai", "whatsapp", "cold"),
    ("Internship for my college project please", "website", "cold"),
    ("hi", "whatsapp", "cold"),
]
PEOPLE = ["Asha", "Ravi", "Meera", "Kabir", "Nisha", "Farhan", "Tara", "Imran", "Leela", "Joseph"]


def person(i):
    """Invented people. example.com belongs to nobody."""
    n = PEOPLE[i % 10]
    return n, None if i % 3 == 0 else f"90000{i:05d}", f"{n.lower()}{i}@example.com" if i % 3 != 1 else None


if __name__ == "__main__":
    import leads
    con = leads.connect()
    for i, (text, source, _) in enumerate(LEADS):
        name, tel, email = person(i)
        leads.save(con, name, tel, email, text, source)
    print(len(LEADS), "practice enquiries are in shop.db. Now: streamlit run board.py --server.port 8502 --server.address localhost")
