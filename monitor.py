import psutil
import shutil

print("=== SYSTEM STATUS ===")

print(f"CPU Usage: {psutil.cpu_percent()}%")

ram = psutil.virtual_memory()
print(f"RAM Usage: {ram.percent}%")

disk = shutil.disk_usage("/")
print(f"Disk Used: {(disk.used / disk.total) * 100:.1f}%")
