
paraules = ["Anna", "cotxe", "elefant", "casa", "illa", "ordinador"]

vocals = ["a", "e", "i", "o", "u"]

paraules_vocals = []

for paraula in paraules:
    if paraula[0].lower() in vocals:
        paraules_vocals.append(paraula)

print("Paraules que comencen per vocal:", paraules_vocals)
