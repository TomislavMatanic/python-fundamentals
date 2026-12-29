import random

rijeci = ["avion", "kamion", "automobil", "ljubav", "sloga"]
rijec = random.choice(rijeci)

max_pokusaji = 5
pogreske = 0
pogodjeno = []

vjesalo = [
    """
     -----

     |   |
         |
         |
         |
    =========
    """,
    """
     -----

     |   |
     O   |
         |
         |
    =========
    """,
    """
     -----

     |   |
     O   |

     |   |
         |
    =========
    """,
    """
     -----

     |   |
     O   |
    /|\\  |
         |
    =========
    """,
    """
     -----

     |   |
     O   |
    /|\\  |
    /    |
    =========
    """,
    """
     -----

     |   |
     O   |
    /|\\  |
    / \\  |
    =========
    """,
]

print("Dobro dosli u igru vjesala")
ime = input("Unesite svoje ime: ")
print("Sretno", ime)

while pogreske < max_pokusaji:
  prikaz = ""

  for r in rijec:
    if r in pogodjeno:
      prikaz += r + " "
    else:
      prikaz += "_ "

  print(vjesalo[pogreske])
  print("Rijec:", prikaz)

  if "_" not in prikaz:
    print("Cestitamo, pobijedili ste")
    print("Rijec je:", rijec)
    break

  pogodak = input("Unesi slovo: ").lower()

  if len(pogodak) != 1:
    print("Molimo vas unosite po jedno slovo")
    continue

  if pogodak in pogodjeno:
    print("To slovo ste vec iskoristili")
    continue

  pogodjeno.append(pogodak)

  if pogodak in rijec:
    print("Tocno slovo")
  else:
    pogreske += 1
    print("Krivo slovo")
else:
  print(vjesalo[pogreske])
  print("Kraj")
  print("Rijec je bila:", rijec)
