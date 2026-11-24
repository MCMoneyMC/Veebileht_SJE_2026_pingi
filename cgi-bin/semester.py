#!/usr/bin/env python3
import itertools
import os
from urllib.parse import parse_qs

def leia_ainete_seis(ained):
    läbitud_ainete_kaalutud_hinded = 0
    läbimata_ainete_mahud = []
    kogu_maht = 0

    for aine in ained:
        maht = int(aine[1])
        kogu_maht += maht

        if aine[0] != '':
            hinne = int(aine[0])
            läbitud_ainete_kaalutud_hinded += hinne * maht
        else:
            läbimata_ainete_mahud.append(maht)
    return läbitud_ainete_kaalutud_hinded, läbimata_ainete_mahud, kogu_maht


def leia_sobivad_hinnete_kombinatsioonid(läbitud_ainete_hinded_kaalutuna, läbimata_ainete_mahud, soovitud_kesmine_kaalutuna):
    hinnete_kombinatsioonid = itertools.product(range(1, 6), repeat=len(läbimata_ainete_mahud))
    sobivad_kombinatsioonid = []

    for kombinatsioon in hinnete_kombinatsioonid:
        kombinatsiooni_hinded_kaalutuna = 0
        for i in range(len(kombinatsioon)):
            kombinatsiooni_hinded_kaalutuna += kombinatsioon[i] * läbimata_ainete_mahud[i]

        if läbitud_ainete_hinded_kaalutuna + kombinatsiooni_hinded_kaalutuna >= soovitud_kesmine_kaalutuna:
            if kombinatsioon not in sobivad_kombinatsioonid:
                sobivad_kombinatsioonid.append(kombinatsioon)
    return [läbimata_ainete_mahud, sobivad_kombinatsioonid]


def ennusta_semestri_hindeid(hinded_apd, soovitud):
    läbitud_ainete_kaalutud_hinnete_summa, läbimata_ainete_mahud, kogu_maht = leia_ainete_seis(hinded_apd)
    soovitud_kesmine_kaalutuna = soovitud * kogu_maht
    return leia_sobivad_hinnete_kombinatsioonid(läbitud_ainete_kaalutud_hinnete_summa, läbimata_ainete_mahud, soovitud_kesmine_kaalutuna)


print("Content-Type: text/plain; charset=utf-8")
print()

query = parse_qs(os.environ.get("QUERY_STRING", ""), keep_blank_values=True)
hinded = query.get("hinne", [])
mahud = query.get("maht", [])
soovitud_str = query.get("soovitud", ["0"])[0].replace(",", ".")

semestri_hinded_mahud = [[h, m] for h, m in zip(hinded, mahud) if m.strip() != ""]

if not semestri_hinded_mahud or not soovitud_str:
    print("Puuduvad andmed arvutamiseks.")
else:
    soovitud = round(float(soovitud_str), 3)
    mahud_tulemus, kombinatsioonid = ennusta_semestri_hindeid(semestri_hinded_mahud, soovitud)

    number_täheks = {5: "A", 4: "B", 3: "C", 2: "D", 1: "E", 0: "F"}

    if not mahud_tulemus:
        print("Kõik sisestatud ained on juba läbitud.")
    elif not kombinatsioonid:
        print("Soovitud keskmist ei ole võimalik saavutada.")
    else:
        print(f"Läbimata ainete mahud (EAP): {mahud_tulemus}")
        print("Sobivad hinnete kombinatsioonid:")
        for komb in kombinatsioonid:
            tähed = [number_täheks[h] for h in komb]
            print(", ".join(tähed))
