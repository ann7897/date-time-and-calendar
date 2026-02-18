import random
import time

def getRandomDate(startdate, endDate ):
    print("printing random date between", startdate, "and ", endDate)
    randomGenerator = random.random()
    dateformat = '%m/%d/%Y'

    startTime = time.mktime(time.strptime(endDate, dateformat))
    endtime = time.mktime(time.strptime(endDate, dateformat))

    randomtime = startTime + randomGenerator * (endtime - startTime)
    randomdate = time.strftime(dateformat, time.localtime(randomtime))
    return randomdate

print ("Random Date = ", getRandomDate("1/1/2016", "12/12/2018"))