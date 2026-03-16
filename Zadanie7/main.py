import random

def wyszukaj_z_wartownikiem(x, lista):
    lista.append(x)
    for i in range(0, len(lista) - 1):
        if lista[i] == x:
            return i
    return -1

def main():
    lista = []
    for i in range(0, 50):
        lista.append(random.randint(1, 100))
    print(lista)
    x = int(input("Podaj liczbę, którą chcesz znaleźć: "))
    wynik = (wyszukaj_z_wartownikiem(x, lista))
    if wynik == -1:
        print("Nie znaleziono szukanej liczby.")
    else:
        print(f"Liczba została znaleziona pod indeksem {wynik}")

if __name__ == "__main__":
    main()
