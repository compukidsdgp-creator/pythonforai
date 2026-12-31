CODE = """
items = []
items.append(amount)
print("total:", sum(items))
"""

print("Without a memory, the list is new in every run:")
for amount in (40, 25):
    exec(CODE)

print()
print("With a memory (this is what st.session_state does):")
memory = {}
for amount in (40, 25):
    if "items" not in memory:
        memory["items"] = []
    items = memory["items"]
    items.append(amount)
    print("total:", sum(items))
