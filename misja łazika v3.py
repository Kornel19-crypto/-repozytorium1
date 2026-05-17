# main.py

import random
import time

# ==================================================
# FUNKCJA MISJI
# ==================================================

def rozpocznij_misje():

    print("=" * 60)
    print("🚀 SYMULATOR MISJI ŁAZIKA 🚀")
    print("=" * 60)

    # ===============================================
    # PARAMETRY STARTOWE
    # ===============================================

    nazwa = input("Podaj nazwę łazika: ")

    while True:
        try:
            x = int(input("Pozycja startowa X (-10 do 10): "))
            y = int(input("Pozycja startowa Y (-10 do 10): "))

            if -10 <= x <= 10 and -10 <= y <= 10:
                break
            else:
                print("Pozycja poza mapą.")
        except:
            print("Podaj poprawne liczby.")

    while True:
        try:
            energia = int(input("Podaj ilość energii (50-150): "))

            if 50 <= energia <= 150:
                break
            else:
                print("Energia musi być od 50 do 150.")
        except:
            print("To musi być liczba.")

    # ===============================================
    # USTAWIENIA ŚWIATA
    # ===============================================

    MIN_X = -10
    MAX_X = 10
    MIN_Y = -10
    MAX_Y = 10

    MAKS_KROKOW = 20
    CEL_PROBEK = 5

    probki = 0
    krok = 0
    naprawy = 0

    historia = []

    print("\n🌍 ŚWIAT SYMULACJI")
    print(f"Granice mapy: X({MIN_X} do {MAX_X})")
    print(f"Granice mapy: Y({MIN_Y} do {MAX_Y})")
    print(f"Cel misji: zebrać {CEL_PROBEK} próbek")
    print(f"Maksymalna liczba kroków: {MAKS_KROKOW}")

    input("\nNaciśnij ENTER aby rozpocząć misję...")

    powod_zakonczenia = ""

    # ===============================================
    # GŁÓWNA PĘTLA
    # ===============================================

    while True:

        krok += 1

        print("\n" + "=" * 60)
        print(f"🛰 KROK {krok}")
        print("=" * 60)

        energia_przed = energia

        print(f"\n📍 Aktualna pozycja: ({x}, {y})")
        print(f"⚡ Energia przed ruchem: {energia_przed}")
        print(f"🪨 Próbki: {probki}/{CEL_PROBEK}")

        # ===========================================
        # RUCH
        # ===========================================

        print("\nKierunki:")
        print("W - góra")
        print("S - dół")
        print("A - lewo")
        print("D - prawo")

        ruch = input("Wybierz ruch: ").lower()

        nowy_x = x
        nowy_y = y

        if ruch == "w":
            nowy_y += 1

        elif ruch == "s":
            nowy_y -= 1

        elif ruch == "a":
            nowy_x -= 1

        elif ruch == "d":
            nowy_x += 1

        else:
            print("❌ Niepoprawny ruch.")
            krok -= 1
            continue

        # ===========================================
        # GRANICE ŚWIATA
        # ===========================================

        if nowy_x < MIN_X or nowy_x > MAX_X:
            print("⛔ Nie możesz wyjechać poza mapę!")
            krok -= 1
            continue

        if nowy_y < MIN_Y or nowy_y > MAX_Y:
            print("⛔ Nie możesz wyjechać poza mapę!")
            krok -= 1
            continue

        # ruch zaakceptowany
        x = nowy_x
        y = nowy_y

        energia -= 5

        print(f"\n➡ Łazik przejechał na ({x}, {y})")
        print("⚡ -5 energii za ruch")

        # ===========================================
        # ZDARZENIA LOSOWE
        # ===========================================

        zdarzenie = random.randint(1, 5)

        # BURZA
        if zdarzenie == 1:

            strata = random.randint(5, 15)

            energia -= strata

            tekst = f"🌪 Burza piaskowa -> strata {strata} energii"

            print("\n" + tekst)

            historia.append(tekst)

        # PRÓBKI
        elif zdarzenie == 2:

            probki += 1

            tekst = "🪨 Znaleziono minerały"

            print("\n" + tekst)

            historia.append(tekst)

        # AWARIA
        elif zdarzenie == 3:

            energia -= 10
            naprawy += 1

            tekst = "🔧 Awaria koła -> -10 energii"

            print("\n" + tekst)

            historia.append(tekst)

        # ŁADOWANIE
        elif zdarzenie == 4:

            bonus = random.randint(10, 20)

            energia += bonus

            tekst = f"🔋 Stacja ładowania -> +{bonus} energii"

            print("\n" + tekst)

            historia.append(tekst)

        # SPOKOJNY TEREN
        else:

            tekst = "🛰 Spokojny teren"

            print("\n" + tekst)

            historia.append(tekst)

        # ===========================================
        # STAN PO RUCHU
        # ===========================================

        if energia < 0:
            energia = 0

        print("\n📊 PODSUMOWANIE KROKU")
        print(f"Energia przed ruchem: {energia_przed}")
        print(f"Energia po ruchu: {energia}")
        print(f"Pozycja końcowa kroku: ({x}, {y})")

        # ===========================================
        # WARUNKI KOŃCA
        # ===========================================

        if energia <= 0:
            powod_zakonczenia = "Brak energii"
            break

        if probki >= CEL_PROBEK:
            powod_zakonczenia = "Zebrano wszystkie próbki"
            break

        if krok >= MAKS_KROKOW:
            powod_zakonczenia = "Przekroczono limit kroków"
            break

        time.sleep(1)

    # ===============================================
    # KONIEC MISJI
    # ===============================================

    print("\n" + "=" * 60)
    print("🏁 KONIEC MISJI")
    print("=" * 60)

    if probki >= CEL_PROBEK:
        wynik = "SUKCES"
        print("✅ Misja zakończona sukcesem!")

    elif energia <= 0:
        wynik = "PORAŻKA"
        print("❌ Łazikowi zabrakło energii.")

    else:
        wynik = "CZĘŚCIOWY SUKCES"
        print("⚠ Osiągnięto limit kroków.")

    # ===============================================
    # RAPORT
    # ===============================================

    print("\n📋 RAPORT KOŃCOWY")
    print("-" * 40)

    print(f"Nazwa łazika: {nazwa}")
    print(f"Pozycja końcowa: ({x}, {y})")
    print(f"Liczba kroków: {krok}")
    print(f"Pozostała energia: {energia}")
    print(f"Zebrane próbki: {probki}")
    print(f"Liczba napraw: {naprawy}")

    print(f"\nPrzyczyna zakończenia: {powod_zakonczenia}")
    print(f"Wynik misji: {wynik}")

    print("\nNajważniejsze zdarzenia:")

    for zd in historia:
        print("-", zd)

# ==================================================
# PONOWNE URUCHOMIENIE
# ==================================================

while True:

    rozpocznij_misje()

    wybor = input("\nCzy chcesz rozpocząć nową misję? (tak/nie): ").lower()

    if wybor != "tak":
        print("\nProgram zakończony.")
        break
