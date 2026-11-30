def celsijs_uz_farenheitu(celsijs):
    # Atgriež temperatūru Fārenheita grādos.
    return round(celsijs * 9 / 5 + 32, 1)


def farenheits_uz_celsiju(farenheits):
    # Atgriež temperatūru Celsija grādos.
    return round((farenheits - 32) * 5 / 9, 1)


if __name__ == "__main__":
    print("1 — no Celsija uz Fārenheita grādiem")
    print("2 — no Fārenheita uz Celsija grādiem")
    izvele = input("Izvēlies 1 vai 2: ").strip()

    if izvele in ("1", "2"):
        ievade = input("Ievadi temperatūru: ")
        try:
            # Pieņem gan komatu, gan punktu kā decimāldaļas atdalītāju.
            temperatura = float(ievade.replace(",", "."))
        except ValueError:
            print("Lūdzu, ievadi skaitli, piemēram, 25,5.")
        else:
            if izvele == "1":
                rezultats = f"{celsijs_uz_farenheitu(temperatura):.1f} °F"
            else:
                rezultats = f"{farenheits_uz_celsiju(temperatura):.1f} °C"
            print(rezultats.replace(".", ","))
    else:
        print("Izvēlies 1 vai 2.")
