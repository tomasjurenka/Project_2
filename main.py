"""
main.py: druhý projekt do Engeto Online Python Akademie

author: Tomáš Jurenka
email: jurenka-tomas@seznam.cz
"""
import random
import time
from colorama import init, Fore, Style
init(autoreset=True)

start = time.time()
print("Hi there!")
print(Fore.RED + 47 * "-")
print("I've generated a random 4 digit number for you.")
print("Let's play a bulls and cows game.")
print(Fore.RED + 47 * "-")
print("Enter a number:")
print(Fore.RED + 47 * "-")

def pc_hada():
    """Vygeneruje tajné čtyřciferné číslo."""
    
    cisla = random.sample(range(10), 4)
    if cisla[0] == 0:
        cisla[0], cisla[1] = cisla[1], cisla[0]
    return "".join(map(str, cisla))

def upozorneni(hrac):
    """Zkontorluje jestli vstup od uživatele je validní."""

    if not hrac.isdigit():
        return "Musíš zadat pouze číslice"
    if hrac[0] == "0":
        return "První číslo nesmí začínat 0"
    if len(hrac) != 4:
        return "Zadej přesně 4 číslice"    
    if len(set(hrac)) != 4:
        return "Číslice se nesmí opakovat"
    return None

def skore(secret: str, guess: str) -> tuple[int, int]:
    """Spočítá správně bulls a cows."""

    bulls = sum(s == g for s, g in zip(secret, guess))
    cows = sum(g in secret for g in guess) - bulls
    return bulls, cows

def plural(n: int, one: str, many: str) -> str:
    """Vrátí správný tvar slova."""

    return one if n == 1 else many

pokusy = 0
tajne = pc_hada()

while True:
    hrac = input(Fore.RED + ">>> " + Fore.YELLOW)
    print(Fore.RED + 47 * "-")

    chyba = upozorneni(hrac)
    if chyba:
        print(chyba)
        continue

    pokusy += 1
    bulls, cows = skore(tajne, hrac)
    print(f"{Fore.YELLOW}{bulls}{Style.RESET_ALL} "
          f"{plural(bulls, 'bull', 'bulls')}"
          f"{Fore.RED},{Style.RESET_ALL} "
          f"{Fore.YELLOW}{cows}{Style.RESET_ALL} "
          f"{plural(cows, 'cow', 'cows')}")

    if bulls == 4:
        end = time.time()
        difference = int(end - start)
        minutes, seconds = divmod(difference, 60) 

        print("Correct, you've guessed the right number")
        print(f"in {pokusy} {plural(pokusy, 'guess', 'guesses')}!")
        print(f"Time taken: {minutes} min {seconds} sec")
        print(Fore.RED + 47 * "-")
        print("That's amazing!")
        break

