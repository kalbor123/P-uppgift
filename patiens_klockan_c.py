"""
KLOCKPATIENS

Det här programmet simulerar kortspelet klockpatiens.
Användaren kan göra två saker:
    1. Simulera en patiens och visuellt se när den lägs ut.
    2. Simulera ett valt antal patienser och se hur många som går ut.

Spelet genomförs genom att en kortlek skapas och blandas. Därefter
läggs 13 kort ut på en rad (en plats för varje klockslag).
Därefter läggs resterande kort ut i turordning på de
platser/kolumner som inte redan har rätt valör/siffra
på rätt "klockslag". När alla kort placerats så avgör programmet
om patiensen gått ut eller inte.

Använder kan mata in egna värden vid två olika tillfällen.
Dels i menyn där användaren får välja om denne vill spela
en patiens eller om denne vill simulera flera och se statistik.
Om man matar in ett felaktigt värde hanteras detta av
felhantering_patiens.

Författare: Kalle Börjesson
Datum <2025-12-03>
"""

import random  # för att blanda korten
import felhantering_patiens  # för felhantering
import time  # för delay när korten läggs ut
import sys   # används för att skriva progress-utskriften på samma rad

ANTAL_PLATSER = 13 #antal "klock-platser"

class Kort:
    """
    Den här klassen representerar ett spelkort.
    Ett kort har en färg (H, S, R, K). samt en valör (1-13).

    När kortet skrivs ut vill vi se färg och valör.
    1, 10, 11, 12, 13 representerar ess, tio, knäckt dam och kung.
    Dessa skrivs inte med siffror utan med A, T, J, D och K istället.
    """

    def __init__(self, färg, valör):
        self.färg = färg
        self.valör = valör

    def __str__(self):
        """
        Gör om kortet till en sträng när det skrivs ut.
        Vi vill ha A för ess, T för tio, J för knäckt, D för dam, K för kung.
        De andra ska skrivas ut med siffran, ex H8 (Hjärter 8).
        """
        symboler = {1: "A", 10: "T", 11: "J", 12: "D", 13: "K"}
        valör_text = symboler.get(self.valör, str(self.valör))

        return f"{self.färg}{valör_text}"  # Om valören inte finns i symbole används siffran


def skapa_kortlek():
    """
    Skapar och blandar en standardkortlek (dvs 52 kort).
    """
    färger = ["H", "S", "R", "K"]  # H = hjärter, S = spader, R = ruter, K = klöver
    kortlek = []  # tom lista
    for f in färger:  # yttre loop
        for valör in range(1, 14):
            kort = Kort(f, valör)
            kortlek.append(kort)

    random.shuffle(kortlek)
    return kortlek


def skapa_tom_klocka():
    """
    Här skapas själva spelplanen.
    Klockan består av 13 platser där ett kort i taget ska placeras.
    Varje plats representeras av en lista med kort.
    Efteråt har klockan ett kort på varje plats.
    Då har kortleken 39 kort kvar.
    """
    klocka = [[] for _ in range(ANTAL_PLATSER)]
    return klocka


def lägg_ut_första_13(kortlek, klocka):
    """
    Tar de 13 första korten från kortleken (som redan är blandad).
    Dörefter placeras ett kort på varje slot.
    Efter detta finns 39 kort kvar.
    """
    for i in range(ANTAL_PLATSER):
        kort = kortlek.pop(0)  # tar det översta kortet ur leken
        klocka[i].append(kort)  # läger det på slot i, i klockan


def visa_klocka(klocka):
    """
    Skriver ut klockan.
    13 kolumner, en per plats. Alla kort i varje hög visas.
    Första kortet skrivs överst.
    """
    max_höjd = max(len(hög) for hög in klocka)

    for rad in range(max_höjd):
        for hög in klocka:
            if len(hög) > rad:
                cell = f"{str(hög[rad]):<4}"
            else:
                cell = " " * 4
            print(cell, end="", flush=True)
            time.sleep(0.3)
        print()

    print()


def rätt_valör_för_plats(plats_index):
    """
Returnerar rätt valör för en viss position.
plats_index är 0-12, men valören ska vara 1-13"""
    return plats_index + 1


def är_rätt_på_rätt_plats(klocka, plats_index):
    """
    Kollar om rätt valör ligger på rätt plats
    Om högen är tom returneras false
    """
    hög = klocka[plats_index]
    if not hög:  # inga kort kvar
        return False
    topp = hög[-1]
    return topp.valör == rätt_valör_för_plats(plats_index)


def lägg_kort_på_första_möjliga_plats(kort, klocka, start_index):
    """
    Lägger kortet på första möjliga plats, med start från start_index
    och sedan runt klockan (mod 13).
    Om alla 13 platser redan har rätt valör returneras None.
    """
    i = start_index
    for _ in range(ANTAL_PLATSER):  # max ett varv runt klockan
        if not är_rätt_på_rätt_plats(klocka, i):
            klocka[i].append(kort)
            return i
        i = (i + 1) % ANTAL_PLATSER  # nästa plats, runt klockan
    return None


def gick_ut(klocka):
    """
    Returnerar true om alla 13 platser har rätt kort.
    Annars false
    """
    for i in range(ANTAL_PLATSER):
        hög = klocka[i]
        if not hög:
            return False
        topp = hög[-1]
        if topp.valör != rätt_valör_för_plats(i):
            return False
    return True


def spela_en_patiens(visa=True):
    """
    Spelar en enskild klockpatiens.
    Om visa=True skrivs klockan och resultatet ut.
    Returnerar True om patiensen går ut, annars false.
    """
    kortlek = skapa_kortlek()
    klocka = skapa_tom_klocka()
    lägg_ut_första_13(kortlek, klocka)

    # vi börjar nästa utlägg från plats 1 (index 0)
    nästa_plats = 0

    while kortlek:
        kort = kortlek.pop(0)

        # lägg kortet med start från nästa_plats
        plats_index = lägg_kort_på_första_möjliga_plats(kort, klocka, nästa_plats)
        if plats_index is None:
            # om alla platser har rätt valör är spelet i princip klart.
            break

        # nästa kort ska börja titta från platsen efter
        nästa_plats = (plats_index + 1) % ANTAL_PLATSER

    resultat = gick_ut(klocka)

    if visa:
        print("\nKLOCKAN\n")
        visa_klocka(klocka)

        if resultat:
            print("\nHögen tog slut och patiensen gick ut.")
        else:
            print("\nHögen tog slut utan att patiensen gick ut.")

    return resultat


def kor_statistik():
    """
    Kör statistik för "n" patienser.
    Frågar använder hur många patienser som ska spelas.
    Simulerar dessa och skriver sedan ut lyckade rundor
    i både antal och procent.
    """
    antal = felhantering_patiens.läs_heltal("Hur många patienser vill du köra? ")

    gick_ut_antal = 0
    steg = max(1, antal // 100) # bestämmer hur ofta procentutskriften uppdaterar.

    for i in range(antal):
        if spela_en_patiens(visa=False):
            gick_ut_antal += 1

        if (i + 1) % steg == 0 or i == antal - 1:
            procent = (i + 1) / antal * 100
            sys.stdout.write(f"\rSpelar patienser... {procent:.1f}% klart")
            sys.stdout.flush()

    print()  # radbyte

    andel = (gick_ut_antal / antal * 100) if antal > 0 else 0

    print(f"\nAv {antal} patienser gick {gick_ut_antal} ut.")
    print(f"Det motsvarar {andel:.1f} %.\n")


def meny():

    """
    Huvudloop för programmet.
    Skriver ut välkomstmeddelande, visar meny och anropar rätt funktion.
    """
    print("\n1. Spela en patiens")
    print("2. Se statistik på hur ofta KLOCKAN går ut:)")
    print("q. Avsluta")

    # Här läser jag in och ser till att det är et av de tre alternativen
    val = felhantering_patiens.läs_menyval(("1", "2", "q"))
    return val


def main():
    print("========================================")
    print("     Välkommen till patiensen KLOCKAN!      ")
    print("========================================")
    print("Det här programmet låter dig spela en patiens som")
    print("heter KLOCKAN eller köra statistik över många spel.")
    print("\nSpelet börjar så fort du gör ett val i menyn nedan.")
    print("Ha så kul!\n")

    while True:
        val = meny()
        if val == "1":
            spela_en_patiens()
        elif val == "2":
            kor_statistik()
        else:
            print("Tack för att du spelade KLOCKAN!")
            break
if __name__ == "__main__":
    main()