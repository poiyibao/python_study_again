import datetime

# 获取当前日期时间 格式 %Y-%m-%d %H:%M:%S

now = datetime.datetime.now()
print(now)
# 获取当前时间 %H:%M:%S
time = datetime.datetime.now().time()
print(time)
# 获取当前日期 %Y-%m-%d
today  = datetime.date.today()
day = datetime.datetime.now().date()
print(today, day)

# 获取星期
weekday = datetime.date.today().weekday()
print(weekday)

# 获取 日期时间的每个部分
datetime_obj = datetime.datetime.now()
year = datetime_obj.year
month = datetime_obj.month
day = datetime_obj.day
hour = datetime_obj.hour
minute = datetime_obj.minute
second = datetime_obj.second
print(year, month, day, hour, minute, second)

# 获取时间差
# 获取日期差
start_date = datetime.datetime(2024, 8, 20)
end_date = datetime.datetime(2024, 8, 27)
delta = end_date - start_date
print(delta)  # 输出 7 days, 0:00:00
# 创建一个时间差
date_delta = datetime.timedelta(days=2, minutes=30, seconds=15, hours=5)
# 时间差计算
compulte_date = start_date + date_delta
print(type(date_delta.days), date_delta.days)
print(compulte_date)

# 日期格式化
standard_time = datetime_obj.strftime("%Y--%m--%d %H::%M::%S")
print(standard_time)
# 日期类型转为字符串
print(str(standard_time))
# 字符串转为日期
print(datetime.datetime.strptime(str(standard_time), "%Y--%m--%d %H::%M::%S").strftime("%Y--%m--%d %H::%M::%S"))