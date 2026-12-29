import random

ime = input("Unesi svoje ime: ")
print("Sretno", ime)

rijeci = ["automobil", "banana", "kamion", "programiranje", "ljubav"]
rijec = random.choice(rijeci)

print("Pogodi rijec")

broj_pokusaja = 12
pogadjanje = ""

while broj_pokusaja > 0:
    broj_pogresaka = 0
    for r in rijec:
        if r in pogadjanje:
            print(r, end=" ")
        else:
            print("_", end=" ")
            broj_pogresaka += 1
    
    print()

    if broj_pogresaka == 0:
        print("Pobijedili ste")
        print("Pogodjena rijec je:", rijec)
        break

    pogodi = input("Pogodi slovo: ").lower()
    if len(pogodi) != 1:
        print("Molimo vas da unosite po 1 znak")
        continue

    pogadjanje += pogodi

    if pogodi not in rijec:
        broj_pokusaja -= 1
        print("Pogresno")
        print("Preostalo", broj_pokusaja, "pokusaja")

        if broj_pokusaja == 0:
            print("Izgubili ste")
            print("Trazena rijec je:", rijec)
