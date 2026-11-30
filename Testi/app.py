try:

    vecums = int(input("Cik tev gadu? "))

    if vecums >= 18:

        print("Tu esi pilngadīgs.")

    else:

        print("Tu vēl neesi pilngadīgs.")

except ValueError:

    print("Lūdzu, ievadi skaitli.")