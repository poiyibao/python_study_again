import os
# 获取当前工作目录
current_cwd = os.getcwd()
print(f"当前工作目录：{current_cwd}")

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

# 路径拼接
full_path = os.path.join("/path", "/main", "/bin")
