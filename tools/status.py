import psutil

print("=== AI OS Status ===")

print(f"CPU: {psutil.cpu_percent()}%")

print(f"Memory: {psutil.virtual_memory().percent}%")

battery = psutil.sensors_battery()

if battery is None:
	print("Battery: Desktop PC (No Battery)")
else:
	print(f"Battery: {battery.percent}%")
