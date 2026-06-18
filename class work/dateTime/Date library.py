import datetime

thisday = datetime.date.today()
print(thisday)
nextday = thisday+ datetime.timedelta(days=10, weeks=10)
print (nextday)