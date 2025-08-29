import psutil

# print("CPU Usage:",psutil.cpu_percent(interval=1),"%")
for proc in psutil.process_iter(['pid','name','username']):
    print(proc.info)