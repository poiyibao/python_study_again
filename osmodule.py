import os
# 获取当前工作目录
current_cwd = os.getcwd()
print(f"当前工作目录：{current_cwd}")

# 切换工作目录
os.chdir('/admin/power')


#创建目录/多级目录
os.mkdir("test_dir")
os.makedirs("test_dir/test_dir1")

#列出目录所有内容
dir_list = os.listdir(".")
print(f"当前目录列表：{dir_list}")

# 文件操作
with open("cidrlist", "w") as f:
    f.write('10.2.156.0/24')

# 重命名
os.rename("cidrlist", "iplist")

# 获取路径的绝对路径
absolute_path = os.path.abspath("test_dir")

# 路径拼接,在路径拼接的时候，如果有一个参数为绝对路径，那之前的所有参数将会丢弃
full_path = os.path.join("path", "main", "bin")

# 删除文件
os.remove('file1')
# 创建空文件
open('new_file', 'a').close()

# 检查目录是否存在
os.path.exists('/home/admin/main')
# 异常处理
try:
    os.remove("file1")
except FileNotFoundError:
    print("file not found")


