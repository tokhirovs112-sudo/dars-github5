def filtr(mahsulotlar):
    return [m for m in mahsulotlar if m['narx'] < 10000 and m['tur'] == 'ichimlik']

mahsulotlar = [
    {'nom': 'Cola', 'narx': 9000, 'tur': 'ichimlik'},
    {'nom': 'Non', 'narx': 3000, 'tur': 'ovqat'},
    {'nom': 'Suv', 'narx': 5000, 'tur': 'ichimlik'}
]
print(filtr(mahsulotlar))