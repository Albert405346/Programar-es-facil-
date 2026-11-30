
#--------------------------------------------------------------------------------------------------
# Programa: A partir de dues llistes (amb paraules i vocals), determinem quines començen en vocal.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 30 / 11 / 2026
#
# Especificacions d'entrada: 2 llistes amb contingut previ.
#--------------------------------------------------------------------------------------------------

paraules = ["clase", "cotxe", "elefant", "casa", "illa", "ordinador"]

vocals = ["a", "e", "i", "o", "u"]

paraules_vocals = []

for paraula in paraules:
    if paraula[0].lower() in vocals:
        paraules_vocals.append(paraula)

print("Paraules que comencen per vocal:", paraules_vocals)
