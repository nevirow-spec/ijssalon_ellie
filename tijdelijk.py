prijzen = {
    "aardbei" : 3,
    "vanille" : 4,
    "chocolade" : 5
}

aanbieding = prijzen["aardbei"] * 0.8

reclame_tekst = f"Vandaag in de aanbieding: vanille-ijs, 1 liter - slechts € {aanbieding}"
reclame_tekst2 = f"{reclame_tekst[:63]}"
reclame_tekst3 = f"{reclame_tekst2}".upper()
reclame_tekst4 = f"{reclame_tekst3}".split()

for el in reclame_tekst4:
    if len(el) > 4: 
        print(el.upper())
    if len(el) <= 4: 
        print(el.lower())