import psutil
import time
# 获取CPU指标
def cpu_info():
    # 线程数
    process = psutil.cpu_count(logical=True)
    # 物理核数
    phy_process = psutil.cpu_count(logical=False)
    # 每个cpu的使用率，间隔：30s
    per_porcess_usage = psutil.cpu_percent(interval=1,percpu=True)
    # cpu平均使用率，间隔30S
    per_porcess_avg_usage = psutil.cpu_percent(interval=1)
    # cpu平均时间负载情况
    cpu_times_percent = psutil.cpu_times_percent(interval=1,percpu=False)
    cpu_info = {
        'cpu_process': process,
        'cpu_phy_process' : phy_process,
        'per_porcess_usage': per_porcess_usage,
        'per_process_avg_usage': per_porcess_avg_usage,
        'cpu_times_percent': cpu_times_percent
    }
    return cpu_info      

# 获取内存指标
def mem_info():
    # 获取内存总量_MB
    mem_total_mb = psutil.virtual_memory().total /1024 /1024
    # 获取内存可用量_MB
    mem_aviable_mb = psutil.virtual_memory().available /1024 /1024
    # 获取内存使用量_MB
    mem_used_mb = psutil.virtual_memory().used /1024 /1024
    # 获取内存使用率
    mem_usage = psutil.virtual_memory().percent
    # 获取交换分区信息_MB
    swap = psutil.swap_memory()
    mem_info = {
        'mem_total_mb': mem_total_mb,
        'mem_used_mb': mem_used_mb,
        'mem_aviable_mb': mem_aviable_mb,
        'mem_usage': mem_usage,
        'swap_total_mb': swap.total/1024 /1024,
        'swap_aviable_mb': swap.free/1024 /1024,
        'swap_percent': swap.percent/1024 /1024
    }
    return mem_info

# 磁盘信息
def dev_system_info():
    # 分区&挂载点
    disk_info = psutil.disk_partitions()
    disk_list = []
    for device in disk_info:
        device_system = {
            'device': device.device,
            'mountpoint': device.mountpoint,
            'fstype': device.fstype,
            'optins': device.fstype,
            # 获取各挂载点的使用率
            'device_total_size_GB': psutil.disk_usage(device.mountpoint).total,
            'device_used_size_GB': psutil.disk_usage(device.mountpoint).used,
            'device_free_size_GB': psutil.disk_usage(device.mountpoint).free,
            'device_used_size_GB': psutil.disk_usage(device.mountpoint).used
        }
        disk_list.append(device_system)
    return disk_list
# 获取磁盘IO
def disk_io():
    # 第一次获取数据（计数器）
    disk_io_info = {}
    fist_counters = psutil.disk_io_counters(perdisk=False)
    time.sleep(5)
    second_counters = psutil.disk_io_counters(perdisk=False)
    # 获取每秒读写速率MB/s
    disk_io_info['read_bytes_MB_s'] = round((second_counters.read_bytes - fist_counters.read_bytes)/5/1024/1024, 4) # type: ignore
    disk_io_info['write_bytes_MB_s'] = round((second_counters.write_bytes - fist_counters.write_bytes)/5/1024/1024, 4)  # type: ignore

    return disk_io_info
 
# 获取网络信息
def network_info():
    network_list = []
    # 计算网络IO
    # 第一次计数
    first_net_io = psutil.net_io_counters(pernic=True)
    time.sleep(5)
    # 第二次计数
    second_net_io = psutil.net_io_counters(pernic=True)
    # 获取网卡基础信息
    for network_name in psutil.net_if_stats().keys():
        if network_name not in ["lo", "Loopback", "vbox", "vmware", "virtual", "docker", "br-", "tun", "tap", "Hyper-V"]:
            netcard_info = {
                'network_name': network_name,
                'net_state': psutil.net_if_stats()[network_name].isup,
                'net_speed': psutil.net_if_stats()[network_name].speed,
                #'net_ipv4_addr': psutil.net_if_addrs()[network_name][0].address,
                'net_send_MB_s': round((second_net_io[network_name].bytes_sent - first_net_io[network_name].bytes_sent)/5/1024/1024, 4),
                'net_recv_MB_s': round((second_net_io[network_name].bytes_recv - first_net_io[network_name].bytes_recv)/5/1024/1024, 4),
                'net_dropin': round((second_net_io[network_name].dropin - first_net_io[network_name].dropin)/5, 4)
            }

            network_list.append(netcard_info)
    return network_list
    
    

def main():
    cpuInfo = cpu_info()
    memInfo = mem_info()
    devices_info = dev_system_info()
    network_list = network_info()
    print("-----------CPU--------------\n")
    print(cpuInfo)
    print("-----------MEM--------------")
    print(memInfo)
    print("-----------DEVICES--------------")
    print(devices_info)
    print("-----------NETS--------------")
    print(network_list)
if __name__ == '__main__':
    main()