def rozbij_na_tokeny(tekst):#rozbija na tokeny i tworzy pusta liste ustawwiajac przy tym indeks =0
    tokeny = []
    i = 0
    while i < len(tekst):#powtarza dopoki sa znaki do checka
        znak = tekst[i]
        if znak.isspace():#sprawdza znaki białe takie jak spacje i przechodzi do kolejnego znaku
            i += 1
            continue
        czy_minus_ujemny = (#sprawdza czy minus jest liczba ujemna a jezeli nie to czy jest znakiem ktory liczy cos
            znak == "-"
            and (
                len(tokeny) == 0
                or tokeny[-1] in ["+", "-", "*", "/", "("]
            )
        )
        if czy_minus_ujemny:
            j = i + 1#pomocniczy inedeks za minusem
            while j < len(tekst) and tekst[j].isspace():#pomija znaki białe
                j += 1
            if j < len(tekst) and tekst[j] == "(":#sprawdza czy po minusie jest nawias
                tokeny.append(-1.0)
                tokeny.append("*")
                i += 1
                continue
        if znak.isdigit() or znak == "." or czy_minus_ujemny:#sprawdza czy zaczyna sie liczba
            liczba_tekst = ""
            if czy_minus_ujemny:
                liczba_tekst += "-"
                i += 1
            kropki = 0
            while i < len(tekst) and (#sprawdza dopoki nie skonczy tekstu
                tekst[i].isdigit() or tekst[i] == "."#liczba moze zawierac liczbe lub kropke
            ):
                if tekst[i] == ".":
                    kropki += 1
                    if kropki > 1:
                        raise ValueError("Za dużo kropek w liczbie.")
                liczba_tekst += tekst[i]#dodaje cyfre lub kropke do liczby
                i += 1
            if liczba_tekst in ["-", ".", "-."]:#wykrywa niekompletna liczbe
                raise ValueError("Niepoprawna liczba.")
            tokeny.append(float(liczba_tekst))#zamienia tekst na liczbe i dodaje ja do listy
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
    wyjscie = []
    stos = []
    for token in tokeny:
        if isinstance(token, float):#sprawdza czy token jest liczbą
            wyjscie.append(token)
        elif token == "(":
            stos.append(token)
        elif token == ")":
            while len(stos) > 0 and stos[-1] != "(":#zdejmuje operatory az do nawiasu
                wyjscie.append(stos.pop())
            if len(stos) == 0:
                raise ValueError("Brak nawiasu otwierającego '('.")

            stos.pop()

        elif token in priorytet:
            while (
                len(stos) > 0
                and stos[-1] != "("
                and priorytet[stos[-1]] >= priorytet[token]
            ):
                wyjscie.append(stos.pop())
            stos.append(token)
    if "(" in stos:
        raise ValueError("Niedomknięty nawias '('.")
    while len(stos) > 0:
        wyjscie.append(stos.pop())
    return wyjscie
def oblicz_onp(onp):
    stos = []
    for token in onp:
        if isinstance(token, float):
            stos.append(token)
        else:
            if len(stos) < 2:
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
    if len(stos) != 1:
        raise ValueError("Błędne wyrażenie.")
    return stos[0]
def ladna_liczba(x):
    if x.is_integer():
        return str(int(x))
    return str(round(x, 6))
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
        )
        print("ONP:  ", onp_tekst)
        print("Wynik:", ladna_liczba(wynik))
    except (ValueError, ZeroDivisionError) as blad:
        print("Błąd:", blad)
