def ortacha_baho(talabalar):
    natija = []
    for ism, baholar in talabalar:
        ortacha = round(sum(baholar) / len(baholar), 2)
        natija.append([ism, ortacha])
    return natija

print(ortacha_baho([['Ali', [5, 4, 3]], ['Gulnoza', [4, 4, 5]]]))