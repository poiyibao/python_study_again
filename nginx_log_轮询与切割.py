"""
nginx日志目录为 /usr/nginx/log/
nginx日志原格式为 access.log error.log
verson: v2
date: 20250822
"""
import os 
import datetime
import sys
# 日志名称
log_name = "access.log"
# 获取位置传参
def get_args():
    today = datetime.date.today()
    path = sys.argv[1]
    days = int(sys.argv[2])
    return path, days, today
# 重置当天的日志
def day_log(logs_path, log_name, today):
    full_path = os.path.join(logs_path,log_name)
    print(full_path)
    if os.path.exists(full_path) :
        today_log_path = f"{full_path}.{today}" 
        os.rename( full_path, today_log_path)
        open(full_path, "a").close()
        print(f"{today}日志已切割")
    else:
        print("日志不存在")
# 判断日志存在周期
def logs_exist_days(logs_path, dates, log_name, today):
    dir_list = os.listdir(logs_path)
    dir_list.pop(dir_list.index(log_name))
    for dir in dir_list:
        if dir.startswith(log_name):
            log_date = datetime.datetime.strptime(dir.split('.')[2], '%Y-%m-%d').date()
            delta_day = today - log_date
            if delta_day.days > dates:
                os.remove(os.path.join(logs_path, dir))
                print(f"已删除过期日志{dir}")
# 主函数
def main():
    path, days, today = get_args()
    print(today,path,days)
    day_log(path, log_name, today)
    logs_exist_days(path, days, log_name, today)

if __name__ == '__main__':
    main()






