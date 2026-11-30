vards = input("Kā tevi sauc? ")

burti = 0
for b in vards:
    if b.lower() in "aāeēiīouū":
        burti += 1

print(f"Tavā vārdā ir {burti} patskaņi.")
