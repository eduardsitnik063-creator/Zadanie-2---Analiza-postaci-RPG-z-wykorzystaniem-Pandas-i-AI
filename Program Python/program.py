import pandas as pd

dane = {
    "postac": [
        "Rycerz A", "Rycerz B", "Rycerz C",
        "Mag A", "Mag B", "Mag C",
        "Lucznik A", "Lucznik B", "Lucznik C"
    ],
    "klasa": [
        "Wojownik", "Wojownik", "Wojownik",
        "Mag", "Mag", "Mag",
        "Lucznik", "Lucznik", "Lucznik"
    ],
    "atak": [70, 75, 65, 95, 100, 90, 85, 82, 88],
    "obrona": [90, 85, 95, 35, 30, 40, 50, 55, 45],
    "wygrane": [6, 7, 5, 8, 7, 6, 7, 6, 8]
}

df = pd.DataFrame(dane)



print(df)

#Zadanie 1 - Wyświetla tabelę postaci
print(df["postac"])

#Zadanie 2 - Wyświetla średni atak
print(df["atak"].mean())

#Zadanie 3 - Wyświetla najwiękrzą liczbę wygranych walk
print(df["wygrane"].max())

#Zadanie 4 - Zmiana danych Rycerza A(atak z 70 do 100) i sprawdzanie nowej średniej ataku
print(df["atak"].mean())

#Zadanie 5 - Wyświetla tablicę postaci które wygrali minimalnie 7 walk
print(df[df["wygrane"] >= 7])

#Zadanie 6 - Sortuje tablicę postaci według ataku od najwyższego do najniższego
print(df.sort_values("atak", ascending=False))

#Zadanie 7 - Wyświetla średni atak dla każdej klasy w formacie tabeli
print(df.groupby("klasa")["atak"].mean())

#Zadanie 8 - Zmiana ataku Maga B z 100 do 90 i wyświetlenie średniego ataku dla klasy Mag
df.loc[df["postac"] == "Mag B", "atak"] = 90
print(df[df["klasa"] == "Mag"]["atak"].mean())