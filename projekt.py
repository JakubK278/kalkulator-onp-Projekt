
def rozbij_na_tokeny(tekst):  # rozbija tekst na pojedyncze tokeny i tworzy pusta liste
    tokeny = []
    i = 0  # indeks do sprawdzania znakow w tekscie

    while i < len(tekst):  # powtarza dopoki nie dojdzie do konca tekstu
        znak = tekst[i]

        if znak.isspace():  # sprawdza czy znak jest spacja i jak tak to go pomija
            i += 1
            continue

        czy_minus_ujemny = (  # sprawdza czy minus oznacza liczbe ujemna a nie odejmowanie
            znak == "-"
            and (
                len(tokeny) == 0
                or tokeny[-1] in ["+", "-", "*", "/", "("]
            )
        )

        if czy_minus_ujemny:
            j = i + 1  # tworzy pomocniczy indeks zeby sprawdzic co jest za minusem
            while j < len(tekst) and tekst[j].isspace():  # pomija spacje po minusie
                j += 1

            if j < len(tekst) and tekst[j] == "(":  # jak po minusie jest nawias to zamienia minus na mnozenie przez -1
                tokeny.append(-1.0)
                tokeny.append("*")
                i += 1
                continue

        if znak.isdigit() or znak == "." or czy_minus_ujemny:  # sprawdza czy zaczyna sie liczba albo liczba ujemna
            liczba_tekst = ""

            if czy_minus_ujemny:  # dodaje minus do liczby jezeli jest ujemna
                liczba_tekst += "-"
                i += 1

            kropki = 0  

            while i < len(tekst) and (  # sprawdza kolejne znaki dopoki nie skonczy sie liczba
                tekst[i].isdigit() or tekst[i] == "."
            ):
                if tekst[i] == ".":  # sprawdza czy nie ma wiecej niz jednej kropki w liczbie
                    kropki += 1
                    if kropki > 1:
                        raise ValueError("Za dużo kropek w liczbie.")

                liczba_tekst += tekst[i]  # dodaje kolejny znak do tworzonej liczby
                i += 1

            if liczba_tekst in ["-", ".", "-."]:  # sprawdza czy liczba nie jest niekompletna
                raise ValueError("Niepoprawna liczba.")

            tokeny.append(float(liczba_tekst))  # zamienia tekst na liczbe i dodaje ja do listy
            continue

        if znak in ["+", "-", "*", "/", "(", ")"]:  
            tokeny.append(znak)
            i += 1
            continue

        raise ValueError(f"Niedozwolony znak: '{znak}'")  

    if len(tokeny) == 0:  
        raise ValueError("Puste wyrażenie.")

    return tokeny


def na_onp(tokeny):
    priorytet = {"+": 1, "-": 1, "*": 2, "/": 2}  
    wyjscie = []  # tutaj bedzie powstawac gotowe wyrazenie ONP
    stos = []  # tutaj przechowuje operatory i nawiasy

    for token in tokeny:
        if isinstance(token, float):  # sprawdza czy token jest liczba i od razu dodaje ja do wyniku
            wyjscie.append(token)

        elif token == "(":  # dodaje nawias otwierajacy na stos
            stos.append(token)

        elif token == ")":  # jak jest nawias zamykajacy to zdejmuje operatory ze stosu
            while len(stos) > 0 and stos[-1] != "(":  # zdejmuje wszystko dopoki nie znajdzie nawiasu otwierajacego
                wyjscie.append(stos.pop())

            if len(stos) == 0:  # sprawdza czy w ogole znaleziono nawias otwierajacy
                raise ValueError("Brak nawiasu otwierającego '('.")

            stos.pop()  # usuwa nawias otwierajacy ze stosu bo nie jest potrzebny w ONP

        elif token in priorytet:
            while (
                len(stos) > 0
                and stos[-1] != "("
                and priorytet[stos[-1]] >= priorytet[token]
            ):  # sprawdza czy na stosie jest operator o takim samym lub wiekszym priorytecie
                wyjscie.append(stos.pop())  # przenosi operator do wyniku

            stos.append(token)  # dodaje nowy operator na stos

    if "(" in stos:  
        raise ValueError("Niedomknięty nawias '('.")

    while len(stos) > 0:  # przenosi wszystkie pozostale operatory ze stosu do wyniku
        wyjscie.append(stos.pop())

    return wyjscie


def oblicz_onp(onp):
    stos = [] 

    for token in onp:
        if isinstance(token, float):  # jezeli token jest liczba to dodaje ja na stos
            stos.append(token)

        else:  
            if len(stos) < 2:  # sprawdza czy sa przynajmniej dwie liczby do obliczenia
                raise ValueError("Błędne wyrażenie.")

            prawa = stos.pop()  
            lewa = stos.pop()  

            if token == "+":  
                stos.append(lewa + prawa)

            elif token == "-":  
                stos.append(lewa - prawa)

            elif token == "*":  
                stos.append(lewa * prawa)

            elif token == "/":  
                if prawa == 0: 
                    raise ZeroDivisionError(
                        "Nie można dzielić przez zero."
                    )
                stos.append(lewa / prawa)

    if len(stos) != 1:  # na koncu powinna zostac tylko jedna liczba czyli wynik
        raise ValueError("Błędne wyrażenie.")

    return stos[0]  


def ladna_liczba(x):
    if x.is_integer():  # sprawdza czy liczba jest calkowita zeby nie wyswietlac .0
        return str(int(x))
    return str(round(x, 6))  # zaokragla liczbe do 6 miejsc po przecinku


while True:
    wejscie = input("Podaj wyrażenie (lub 'exit'): ").strip()  

    if wejscie.lower() == "exit":  
        break

    try:  
        tokeny = rozbij_na_tokeny(wejscie) 
        onp = na_onp(tokeny)  
        wynik = oblicz_onp(onp)  

        onp_tekst = " ".join(
            ladna_liczba(el) if isinstance(el, float) else el
            for el in onp
        )  # zamienia tokeny ONP na tekst zeby mozna bylo je normalnie wyswietlic

        print("ONP:  ", onp_tekst) 
        print("Wynik:", ladna_liczba(wynik))  

    except (ValueError, ZeroDivisionError) as blad:  # przechwytuje bledy zeby program sie nie wylaczyl
        print("Błąd:", blad)  
