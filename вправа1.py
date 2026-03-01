from random import*

graid = []

for i in range(10):
    a = round(uniform(0, 6), 2)
    graid.append(a)

print('Оцінки суддів:')
print (graid)

max_graid = max(graid)
max_index = graid.index(max_graid)
min_graid = min(graid)
min_index = graid.index(min_graid)
print('Максимальна оцінка -', max_graid)
print('Мінімальна оцінка -', min_graid)

graid.remove(max_graid)
graid.remove(min_graid)

print('Оцінки суддів без максимального та мінімального балу:')
print(graid)

s = round(sum(graid), 1)
print('Сумарний бал -', s)