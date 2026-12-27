stanje = 100
while True:
    print("\n1 - Provjera stanja")
    print("2 - Uplata stanja")
    print("3 - Isplata novca")
    print("4 - Izlaz iz programa")

    unos = input("Odaberi opciju: ")


    if unos == "1":
        print(stanje)
    elif unos == "2":
        iznos = float(input("Unesi iznos koji zelis uplatiti: "))
        if(iznos <= 0):
            print("Greska, iznos mora biti veci od 0")
        else:
            stanje = stanje + iznos
    elif unos == "3":
        iznos = float(input("Unesi iznos koji zelis isplatiti: "))
        if(iznos <= 0):
            print("Greska, iznos mora biti veci od 0")
        elif iznos > stanje:
            print("Nedovoljno sredstava")
        else:
            stanje = stanje - iznos
    elif unos == "4":
        print("Hvala")
        break
    else:
        print("Nepoznata opcija")