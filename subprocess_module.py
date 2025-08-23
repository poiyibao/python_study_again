import subprocess

ip_info = subprocess.run(
    ["ipconfig"],
    text=True,
    capture_output=True
)
print(ip_info)