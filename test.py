import psutil
import socket
import platform
import datetime
import os
from jinja2 import Environment, FileSystemLoader

# --- Collecte des données système ---
machine_name = platform.node()
operating_system = f"{platform.system()} {platform.release()}"
uptime_seconds = (datetime.datetime.now() - datetime.datetime.fromtimestamp(psutil.boot_time())).total_seconds()
system_uptime = str(datetime.timedelta(seconds=int(uptime_seconds)))
user_count = len(psutil.users())

# CPU
cpu_cores = psutil.cpu_count(logical=True)
cpu_frequency = psutil.cpu_freq().current
cpu_usage = psutil.cpu_percent(interval=1)

# Mémoire
ram_total = round(psutil.virtual_memory().total / (1024 ** 3), 2)  # GB
ram_used = round(psutil.virtual_memory().used / (1024 ** 3), 2)    # GB
ram_percentage = psutil.virtual_memory().percent

# Réseau
primary_ip = socket.gethostbyname(socket.gethostname())

# Scan fichiers
folder_to_scan = "."
total_files = 0
text_files = 0
image_files = 0
other_files = 0

for root, dirs, files in os.walk(folder_to_scan):
    for file in files:
        total_files += 1
        if file.endswith(('.txt', '.md', '.log')):
            text_files += 1
        elif file.endswith(('.png', '.jpg', '.jpeg', '.gif')):
            image_files += 1
        else:
            other_files += 1

# Timestamp
timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# --- Contexte Jinja2 ---
context = {
    "page_title": "System Report",
    "system_name": machine_name,
    "timestamp": timestamp,
    "machine_name": machine_name,
    "operating_system": operating_system,
    "system_uptime": system_uptime,
    "user_count": user_count,
    "cpu_cores": cpu_cores,
    "cpu_frequency": round(cpu_frequency, 2),
    "cpu_usage": cpu_usage,
    "ram_total": ram_total,
    "ram_used": ram_used,
    "ram_percentage": ram_percentage,
    "primary_ip": primary_ip,
    "top_process_1": "N/A",
    "top_process_2": "N/A",
    "top_process_3": "N/A",
    "total_files": total_files,
    "text_files": text_files,
    "image_files": image_files,
    "other_files": other_files
}

# --- Génération du rapport HTML ---
env = Environment(loader=FileSystemLoader('.'))
template = env.get_template('template.html')
output = template.render(context)

with open("system_report.html", "w", encoding="utf-8") as f:
    f.write(output)

print("✔ Rapport généré : system_report.html")
