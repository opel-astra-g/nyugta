import math

def csillag_sor(hossz):
    for i in range(hossz-1):
        print("*", end="")
    print("*")

def egyenlo_sor(hossz):
    for i in range(hossz-1):
        print("=", end="")
    print("=")

def vonal_sor(hossz):
    for i in range(hossz):
        print("_", end="")

def main():
    szelesseg = 25
    tetel_nevek, tetel_ertekek, szervizdij, ceg_nev = adat_bekeres()
    print()
    csillag_kocka("Nyugta", szelesseg)
    tetelek(tetel_nevek, tetel_ertekek, szelesseg)
    kozepso_resz(sum(tetel_ertekek), szervizdij, szelesseg)
    iras_resz(szelesseg)
    csillag_kocka(ceg_nev, szelesseg)

def csak_print(tetel_nevek, tetel_ertekek, ceg_nev, szelesseg):
    szervizdij = round(sum(tetel_ertekek) * 0.1, 2)

    csillag_kocka("Nyugta", szelesseg)
    tetelek(tetel_nevek, tetel_ertekek, szelesseg)
    kozepso_resz(sum(tetel_ertekek), szervizdij, szelesseg)
    iras_resz(szelesseg)
    csillag_kocka(ceg_nev, szelesseg)

def csillag_kocka(kozep_szo, sor_hossz):
    csillag_sor(sor_hossz)
    csillag_sor_szoval(kozep_szo, sor_hossz)
    csillag_sor(sor_hossz)

def iras_resz(szelesseg):
    vonal_sor(9)
    szokoz_print(szelesseg-18)
    vonal_sor(9)

    print("\n  Dátum", end="")
    szokoz_print(szelesseg-2-(len("  Dátum") + len(" Név")))
    print("Név")

def kozepso_resz(tetel_ertek_sum, szervizdij, szelesseg):
    egyenlo_sor(szelesseg)

    print("Összesen:", end="")
    szokoz_print(szelesseg - (len("Összesen:") + len(str(round(tetel_ertek_sum, 2))) + 3))
    print(round(tetel_ertek_sum, 2), "Ft")

    print("Szervízdíj:", end="")
    szokoz_print(szelesseg-(len("Szervízdíj:") + len(str(round(szervizdij, 2))) + 3))
    print(round(szervizdij, 2), "Ft")

    egyenlo_sor(szelesseg)

    print("Fizetendő:", end="")
    szokoz_print(szelesseg-(len("Fizetendő:") + len(str(round(tetel_ertek_sum+szervizdij, 2))) + 3))
    print(round(tetel_ertek_sum+szervizdij, 2), "Ft")

def tetelek(tetel_nevek, tetel_ertekek, sor_hossz):
    for i in range(len(tetel_nevek)):
        print(tetel_nevek[i], end="")
        szokoz_print(sor_hossz-(len(str(tetel_nevek[i])) + len(str(tetel_ertekek[i])) + 3))
        print(tetel_ertekek[i], "Ft")

def csillag_sor_szoval(kozep_szo, sor_hossz):
    szo_hossz = len(kozep_szo)
    if szo_hossz < sor_hossz - 4:
        print("*", end="")

        szokoz = sor_hossz - szo_hossz - 2
        szokoz_fel = szokoz / 2

        if szokoz % 2 == 0:
            szokoz_bal = szokoz_fel
            szokoz_jobb = szokoz_fel
        else: 
            szokoz_bal = szokoz_fel - 0.5
            szokoz_jobb = szokoz_fel + 0.5

        szokoz_print(int(szokoz_bal))
        print(kozep_szo, end="")
        szokoz_print(int(szokoz_jobb))

        print("*")

    else:
        karakter_mennyiseg = sor_hossz - 4
        sor_mennyiseg = math.ceil(szo_hossz / karakter_mennyiseg)
        szo_reszlet = szo_megvagas(karakter_mennyiseg, kozep_szo, sor_mennyiseg)

        for i in range(sor_mennyiseg):
            print("*", end="")

            szokoz = sor_hossz - len(szo_reszlet[i]) - 2
            szokoz_fel = szokoz / 2

            if szokoz % 2 == 0:
                szokoz_bal = szokoz_fel
                szokoz_jobb = szokoz_fel
            else: 
                szokoz_bal = szokoz_fel - 0.5
                szokoz_jobb = szokoz_fel + 0.5

            szokoz_print(int(szokoz_bal))
            print(szo_reszlet[i], end="")
            szokoz_print(int(szokoz_jobb))

            print("*")

def szo_megvagas(karakter_mennyiseg, kozep_szo, sor_mennyiseg):
    legutobbi_index = 0
    szo_reszletek = []
    for i in range(sor_mennyiseg-1):
        szo_reszletek.append(kozep_szo[legutobbi_index:karakter_mennyiseg+legutobbi_index])
        legutobbi_index += karakter_mennyiseg
    szo_reszletek.append(kozep_szo[legutobbi_index:])

    return szo_reszletek

def szokoz_print(mennyiseg):
    for i in range(mennyiseg):
        print(" ", end="")

def adat_bekeres():
    sok_adat = input("Szeretnél megadni specifikus adatokat a számlához? (igen/nem) \n>")
    if sok_adat == "nem" or sok_adat == "":
        tetel_nevek = ["tétel1", "tétel2", "tétel3"]
        tetel_ertekek = [1234.20, 45.12, 232.35]
        szervizdij = round(sum(tetel_ertekek) * 0.1, 2)
        ceg_nev = "CÉG"
    else:
        hany_tetel = int(input("Hány tétel legyen a számlán: "))
        tetel_nevek = []
        tetel_ertekek = []
        for i in range(hany_tetel):
            tetel_nevek.append(input(f"{i+1} tétel név: "))
            tetel_ertekek.append(round(float(input(f"{i+1} tétel érték: ")), 2))
        szervizdij = round(sum(tetel_ertekek) * 0.1, 2)
        ceg_nev = input("Cég neve: ")

    return tetel_nevek, tetel_ertekek, szervizdij, ceg_nev

if __name__ == "__main__":
    main()