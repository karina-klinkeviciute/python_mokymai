from datetime import datetime, time

gimimo_data = datetime(1979, 7, 29)

pilni_metai = datetime.now().year - gimimo_data.year

if gimimo_data.month > datetime.now().month:
    pilni_metai -= 1

elif gimimo_data.month == datetime.now().month:
    if gimimo_data.day > datetime.now().day:
        pilni_metai -= 1

print(pilni_metai)

nugyventa = gimimo_data - datetime.now()

print(nugyventa.days)
print(nugyventa.seconds)

5/2 2 1