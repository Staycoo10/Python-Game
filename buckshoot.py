import random

HP_START = 3  

def genereaza_incarcator():
    while True:
        total = random.randint(3, 6)
        pline = random.randint(1, 3)
        if total == 3 and pline == 3: 
            continue
        incarcator = [1] * pline + [0] * (total - pline)
        random.shuffle(incarcator)
        return incarcator


def citeste_alegere():
    while True:
        text = input("1 = tragi în adversar, 2 = tragi în tine: ").strip()
        if text == "1":
            return "adversar"
        elif text == "2":
            return "jucator"
        else:
            print("Alege 1 sau 2!")


def aplica_tragere(stare, tinta, cartus):
    """Scade 1 HP dacă cartușul e plin; returnează True dacă a lovit."""
    if cartus == 1:
        stare[tinta] -= 1
        return True
    return False

def joc():
    """Rulează jocul până unul ajunge la 0 HP."""
    stare = {"jucator": HP_START, "adversar": HP_START}
    tura = "jucator"

    while stare["jucator"] > 0 and stare["adversar"] > 0:
        incarcator = genereaza_incarcator()
        print("\n=== RELOAD:", len(incarcator), "cartușe,", incarcator.count(1), "pline ===")

        while len(incarcator) > 0:
            if tura == "jucator":
                tinta = citeste_alegere()
            else:
                tinta = random.choice(["jucator", "adversar"])
                print("Adversarul trage în", "tine" if tinta == "jucator" else "el")

            cartus = incarcator.pop(0)
            lovit = aplica_tragere(stare, tinta, cartus)
            print("Cartuș", "PLIN!" if cartus == 1 else "gol.")
            print("HP tu:", stare["jucator"], "| HP adversar:", stare["adversar"])

            if lovit:  # cineva a pierdut 1 HP -> reload
                tura = "adversar" if tura == "jucator" else "jucator"
                break

            if tinta == tura:  # s-a tras în sine cu cartuș gol -> tură extra
                print("Gol în tine -> mai tragi o dată!")
                continue

            tura = "adversar" if tura == "jucator" else "jucator"

    print("\nAI CÂȘTIGAT!" if stare["adversar"] <= 0 else "\nAI PIERDUT!")

if __name__ == "__main__":
    joc()