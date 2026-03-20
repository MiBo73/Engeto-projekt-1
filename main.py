
# Projekt: Textový analyzátor

TEXTS = [
    '''Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.''',
    '''At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.''',
    '''The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossils in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to those
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present.'''
]

uzivatele = {
    "bob": "123",
    "ann": "pass123",
    "mike": "password12",
    "liz": "pass123"
}

jmeno = input("username: ")
heslo = input("password: ")
is_valid = True     # zadávané hodnoty jsou správné skrz celý skript
print("-" * 40)

# 1. Kontrola jména a hesla
# pokud je registrovaný, pozdrav jej a umožni mu analyzovat texty
# pokud není registrovaný, upozorni jej a ukonči program

if uzivatele.get(jmeno) == heslo:
    print(f"Welcome to the app, {jmeno.capitalize()}.")
else:
    print("Unregistered user, terminating the program..")
    is_valid = False

# 2. Výpis počtu textů. Počítáme s tím, že vždy bude min. jeden text ke zkoumání

if is_valid:
    if len(TEXTS) == 1:
        print(f"We have {len(TEXTS)} text to be analyzed.")     # jeden text
    else:
        print(f"We have {len(TEXTS)} texts to be analyzed.")    # více textů
    print("-" * 40)

    # 3. Výběr čísla textu ke zkoumání
    vyber_textu = input(f"Enter a number btw. 1 and {len(TEXTS)} to select: ")

    # 4. Naplnění list seznam_slov vybraným textem
    if vyber_textu.isdecimal():
        index_textu = int(vyber_textu) - 1
        if 0 <= index_textu < len(TEXTS):
            seznam_slov = TEXTS[index_textu].split()       # seznam slov vybraneho textu
        else:
            print("Entered number is out of requested range, terminating the program.")
            is_valid = False
    else:
        print("Entered character is not number, terminating the program.")
        is_valid = False

# 4. Analýza textu

slova_pocet = 0
slova_velka = 0
slova_mala = 0
slova_Title = 0
slova_celocislo = 0

pocet_cisel = 0
soucet_cisel = 0
cetnost_delek = {}

if is_valid:
    for slovo in seznam_slov:
        ciste_slovo = slovo.strip(".,;:")   # ocisteni slova od interpunkcí...

        if ciste_slovo.isupper():           # celé VELKYMI ZNAKY
            slova_velka += 1
        elif ciste_slovo.islower():         # celé malými znaky
            slova_mala += 1
        elif ciste_slovo.istitle():         # začíná Velkým znakem
            slova_Title += 1
        elif ciste_slovo.isdigit():         # celočíslo
            slova_celocislo += 1
            soucet_cisel += int(ciste_slovo)

        delka = len(ciste_slovo)            # pro četnost délek slov
        cetnost_delek[delka] = cetnost_delek.get(delka, 0) + 1

    print("-" * 40)
    print(f"There are {len(seznam_slov)} words in the selected text.")
    print(f"There are {slova_Title} titlecase words.")
    print(f"There are {slova_velka} uppercase words.")
    print(f"There are {slova_mala} lowercase words.")
    print(f"There are {slova_celocislo} numeric strings.")
    print(f"The sum of all the numbers {soucet_cisel}.")

    print("-" * 40)
    print(f"{'LEN':>3}| {'OCCURRENCES':<18} |NR.")

    # Výpis četnosti délek slov

    print("-" * 40)

    for delka in sorted(cetnost_delek):
        print(f"{delka:>3}| {"*" * cetnost_delek[delka]:<18} |{cetnost_delek[delka]}")
