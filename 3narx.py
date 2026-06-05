def eng_arzon(mahsulotlar):
    return [[nom, min(narxlar)] for nom, narxlar in mahsulotlar]

print(eng_arzon([['Olma', [12000, 11000, 11500]], ['Banan', [13000, 12500]]]))