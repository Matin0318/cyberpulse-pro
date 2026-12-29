import psutil
import platform
import socket

class CyberPulseEngine:
    def __init__(self):
        pass

    def get_system_stats(self):
        try:
            cpu_usage = psutil.cpu_percent(interval=0.1)
            ram = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            
            return {
                "cpu_percent": cpu_usage,
                "ram_percent": ram.percent,
                "ram_used_gb": round(ram.used / (1024**3), 2),
                "ram_total_gb": round(ram.total / (1024**3), 2),
                "disk_percent": disk.percent,
                "disk_used_gb": round(disk.used / (1024**3), 2),
                "disk_total_gb": round(disk.total / (1024**3), 2),
                "hostname": socket.gethostname(),
                "platform": platform.system() + " " + platform.release()
            }
        except Exception:
            return {
                "cpu_percent": 0.0,
                "ram_percent": 0.0,
                "ram_used_gb": 0,
                "ram_total_gb": 0,
                "disk_percent": 0.0,
                "disk_used_gb": 0,
                "disk_total_gb": 0,
                "hostname": "Unknown",
                "platform": "Unknown"
            }
