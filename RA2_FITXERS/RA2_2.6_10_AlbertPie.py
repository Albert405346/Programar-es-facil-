
#-------------------------------------------------------------------------
# Programa: Obrir un fitxer i simular un error emprant diferents mètodes.
# Autor: Albert Pie Santamaria
# Curs: 1rº asix
# Data: 14 / 12 / 2026
#-------------------------------------------------------------------------

# SENSE WITH, MANUALMENT, AMB .OPEN/CLOSE()

# Iniciem una variable amb el valor 'None', que, no li associa cap arxiu.

fitxer = None 

try:
    # Obrir el fitxer.
    fitxer = open("dades06.txt", "r")

    print("Manualment:")

    # Llegir el contingut.
    contingut = fitxer.read()

    print(contingut)

    # Simular un error.
    raise ValueError("Error durant la lectura")

except ValueError as e:
    print("S'ha produït un error:", e)

finally:
    # Tancar el fitxer sempre.
    if fitxer is not None:
        fitxer.close()
        print("El fitxer s'ha tancat correctament.")

# AMB WITH

try:
    # Obrir l'arxiu.
    with open("dades06.txt", "r") as fitxer:

        print("Amb with:")

        # Llegir el contingut.
        contingut = fitxer.read()

        print(contingut)

        # Simular un error.
        raise ValueError("Error durant la lectura")

except ValueError as e:
    print("S'ha produït un error:", e)

print("El fitxer s'ha tancat automàticament.")

# El fitxer es tanca automàticament.