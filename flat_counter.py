NUMBER_OF_ENTRANCES = 5
FLATS_PER_ENTRANCE = 20
FLATS_PER_FLOOR = 4
floors_per_entrance = FLATS_PER_ENTRANCE / FLATS_PER_FLOOR
number_of_flats = NUMBER_OF_ENTRANCES * FLATS_PER_ENTRANCE
flat = int(input(f'Введите номер квартиры от 1 до {number_of_flats}: '))
entrance = (flat - 1) // FLATS_PER_ENTRANCE + 1
floor = int((flat - 1) % FLATS_PER_ENTRANCE // FLATS_PER_FLOOR + 1)
print(f'Квартира № {flat} расположена в {entrance} подъезде на {floor} этаже.')
