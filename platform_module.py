import platform

def get_platform_info():
    platform_info = {}
    platform_info['os_name'] = platform.system()
    platform_info['os_release'] = platform.release()
    platform_info['os_machine'] = platform.machine()
    platform_info['os_cpu'] = platform.processor()
    platform_info['hostname'] = platform.node()
    return platform_info

if __name__ == "__main__":
    platform_info = get_platform_info()
    print(platform_info)
