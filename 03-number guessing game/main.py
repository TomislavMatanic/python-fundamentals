import random

def prikazi_pravila():
    print("Dobrodosli u igru pogadjanja brojeva")
    print("Broj je odabran izmedju 1 i 100")
    print("Imate 7 pokusaja da pogodite broj\n")

def igra():
    pocetak = 1
    kraj = 100
    pokusaj = 7
    tajni_broj = random.randint(pocetak, kraj)

    while pokusaj > 0:
        print(f"Preostalo pokusaja: {pokusaj}")
        print(f"Odaberi broj izmedju {pocetak} i {kraj}")
        broj = int(input("Unesi svoj broj: "))

        pokusaj -= 1

        if broj == tajni_broj:
            print(f"Bravo! Pogodio si broj {tajni_broj}!")
            break
        elif broj < tajni_broj:
            print("Tajni broj je veci.\n")
        else:
            print("Tajni broj je manji.\n")

    if pokusaj == 0 and broj != tajni_broj:
        print(f"Kraj igre! Tajni broj je bio {tajni_broj}.")

prikazi_pravila()
igra()
