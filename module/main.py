# import Calculator
# import multiply
# import subtract

# print(Calculator.add(50,60))

# print(multiply.bhavesh(100,150))

# print(subtract.daksh(10,15))


# import datetime

# current_date = datetime.date.today()
# current_time = datetime.datetime.now()

# print("Date:", current_date)
# print("Date and Time:", current_time)




# import datetime

# dob = datetime.date(2000, 5, 15)

# print(dob)
# print("Year:", dob.year)
# print("Month:", dob.month)
# print("Day:", dob.day)




# from datetime import datetime

# now  = datetime.now()

# print(now.strftime("%d-%m-%Y"))
# print(now.strftime("%d %B %Y"))
# print(now.strftime("%I:%M %p"))


# from datetime import datetime

# date_string = "17-12-2026"

# converted_date = datetime.strptime(date_string, "%d-%m-%Y")

# print(converted_date)
# print(type(converted_date))



# from datetime import date

# date1 = date(2026, 12, 11)
# date2 = date(2026, 12, 25)

# difference = date2 - date1

# print(difference.days)


# import time

# print(time.time())



# import time

# print("Start")

# # time.sleep(1)

# print("End")



# import time

# current_time = time.localtime()

# print(time.strftime("%d-%b-%Y %H:%M:%S", current_time))




# import time

# start = time.perf_counter()

# total = 0
# for number in range(1_000_000):
#     total += number

# end = time.perf_counter()

# print("Execution time:", end - start, "seconds")


# import time

# start = time.perf_counter()


# name = input("enter your name")

# end = time.perf_counter()


# print("Execution time:", end - start, "seconds")




import math

# print(math.sqrt(25))   # Square root
# print(math.pow(2, 3))  # 2 ki power 3
# print(math.factorial(5))
# print(math.ceil(4.2))
# print(math.floor(4.8))


def power(a, b):
    return a ** b

pow = power(2,3)
print(pow)