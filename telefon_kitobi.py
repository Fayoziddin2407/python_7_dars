kitob={
    "Ali": "+998901112233",
    "Vali": "+998902223344",
    "Aziza": "+998903334455",
    "G'ani": "+998904445566",
}
saralangan=sorted(kitob.items(), key=lambda x: len(x[0]))

for ism, raqam in saralangan:
    print(ism, raqam)