dane = []
plik = open('przyklad.txt', 'r')

for linijka in plik:
    linijka = linijka.strip()
    dane.append(linijka)

litera = dane[0][-1]

encja = ""

alfabet = [""]

DOPISZ = 0
USUN = 0
ZMIEN = 0
PRZESUN = 0

for a in dane:
    ostatnia = 0
    literka = a[-1]
    if "DOPISZ" in a:
        encja = encja + literka
        if ostatnia == DOPISZ:
            DOPISZ=DOPISZ+1
        

        DOPISZ=DOPISZ+1
        ostatnia = DOPISZ
    elif "USUN" in a:
        encja = encja[:-1]
        USUN = USUN+1
    elif "ZMIEN" in a:
        encja = encja[:-1]
        encja = encja + literka
        ZMIEN = ZMIEN+1
    elif "PRZESUN" in a:
        PRZESUN = PRZESUN+1

        pierwszalitera = encja.find(literka)

        znak = ord(encja[pierwszalitera])

        if znak < 90:
            znak = znak + 1
        elif znak == 90:
            znak = 65

        nowyznak = chr(znak)

        encja = encja[:pierwszalitera] + nowyznak + encja[pierwszalitera+1:]
    


odpowiedz1 = len(encja)
odpowiedz2 = max(DOPISZ,USUN,ZMIEN,PRZESUN)
print(odpowiedz1,odpowiedz2)



    
