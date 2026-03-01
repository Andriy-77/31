week1 = [12.5, 13.8, 14.2, 15.0, 16.5, 17.8, 18.3]
week2 = [11.0, 12.5, 13.0, 14.5, 15.2, 16.8, 17.5]

week = week1 + week2
print(week)

print('Максимальна температура -', max(week))
print('Мінімальна температура -', min(week))

Sa = round(sum(week)/14, 1)
print('Середня температура -', Sa)

weekend = []
#weekend.extend([week1[5], week1[6], week2[5], week2[6]])
#weekend.extend([week1[5:7], week1[5:7]])
weekend.extend([week1[5:7], week1[12:14]])

print('Температура в вихідні дні -', weekend)