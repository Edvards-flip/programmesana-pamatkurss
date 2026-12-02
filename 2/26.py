""" Edvards Gedrovics; 02.12.2026; Spēles mērķis: aprēķināt, cik punktu varonis iegūst duelī. """

vards = input("Ievadi varoņa vārdu: ")

speks = int(input("Uzbrukuma spēks: "))

veiksme = float(input("Veiksmes koeficients: "))

rezultats = (speks ** 2) * veiksme + speks

print(f"{vards} duelī iegūst {rezultats:.1f} punktus!")
