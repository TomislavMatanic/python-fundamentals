zadaci = []
while True:
    print("\n 1 - Dodaj novi zadatak")
    print(" 2 - Prikazi sve zadatke")
    print(" 3 - Obrisi zadatak")
    print(" 4 - Izlaz iz programa")

    unos = input("Odaberi opciju: ")


    if unos == "1":
        zadatak = str(input("Dodaj novi zadatak"))
        zadaci.append(zadatak)
    elif unos == "2":
        for z in zadaci:
            print(z)
    elif unos == "3":
        zadatak = str(input("Obrisi zadatak: "))
        zadaci.remove(zadatak)
        for z in zadaci:
            print(z)
    elif unos == "4":
        print("Hvala")
        break
    else:
        print("Nepoznata opcija")
