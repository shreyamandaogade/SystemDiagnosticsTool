import platform
import psutil
import socket

def get_system_info():
    return {
        "OS": platform.system(),
        "OS Version": platform.version(),
        "Machine": platform.machine(),
        "Processor": platform.processor()
    }

def get_cpu_info():
    return {
        "CPU Usage": psutil.cpu_percent(interval=1),
        "CPU Cores": psutil.cpu_count(logical=True)
    }

def get_memory_info():
    memory = psutil.virtual_memory()
    return {
        "Total RAM (GB)": round(memory.total / (1024**3), 2),
        "Used RAM (GB)": round(memory.used / (1024**3), 2),
        "RAM Usage (%)": memory.percent
    }

def get_disk_info():
    disk = psutil.disk_usage("/")
    return {
        "Total Disk (GB)": round(disk.total / (1024**3), 2),
        "Free Disk (GB)": round(disk.free / (1024**3), 2),
        "Disk Usage (%)": disk.percent
    }

def get_network_info():
    hostname = socket.gethostname()
    ip = socket.gethostbyname(hostname)
    return {
        "Hostname": hostname,
        "IP Address": ip
    }