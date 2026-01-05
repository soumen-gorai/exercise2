#1ST WAY TO REPRESENT. 
import time
timestamp = time.strftime('%H:%M:%S')
print(timestamp)
#here we need to be put any number between (0-23) because this is 24 hours format
12
if(timestamp>'04:29:59' and timestamp<'12:00:00'):
  print("HI Good Morning Sir. Have A Nice Day.")
elif(timestamp>='12:00:00' and timestamp<='14:59:59'):
  print("Hi Good Noon Sir. How Are You?")
elif(timestamp>'14:59:59' and timestamp<='17:59:59'):
  print("Hi Good Afternoon Sir. How Can I Help You?")
elif(timestamp>'17:59:59' and timestamp<='19:59:59'):
  print("Hi Good Evening Sir.What Are You Want? ") 
else:
  print("Hi Good Night Sir.How Was Your Day Going?") 

#2ND TYPE TO REPRESENT.       
# import datetime
# currentTime = datetime.datetime.now()
# currentTime.hour
# 0

# if currentTime.hour < 12:
#      print('Good morning.')
# elif 12 <= currentTime.hour < 15:
#       print('Good noon.')
# elif currentTime.hour>=15 and  currentTime.hour < 18:
#   print('good afternoon')
# elif currentTime.hour>=18 and  currentTime.hour < 20:
#   print('good evening')

# else:
#     print('Good night.')

#THE WAY TO REPRESENT TIME.
#HERE TIME IS 24 HOURS FORMAT.
# import time
# timestamp = time.strftime('%H:%M:%S')
# print(timestamp)
# timestamp =(time.strftime('%H'))
# print(timestamp)
# timestamp =(time.strftime('%M'))
# print(timestamp)
# timestamp =(time.strftime('%S'))
# print(timestamp)

#THE 2ND WAY TO REPRESENT TIME.
#HERE TIME IS 12 HOURS FORMAT.
# import time
# timestamp = time.strftime('%I:%M:%S:P')
# print(timestamp)
# timestamp =(time.strftime('%I'))
# print(timestamp)
# timestamp =(time.strftime('%M'))
# print(timestamp)
# timestamp =(time.strftime('%S'))
# print(timestamp)
# timestamp =(time.strftime('%P'))
# print(timestamp)