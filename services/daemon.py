import time
import psutil

try:
	while True:
		cpu = psutil.cpu_percent()

		print(f"CPU Usage: {cpu}%")

		if cpu > 80:
			print("Warning: High CPU usage!")

		time.sleep(5)
except KeyboardInterrupt:
	print("\nAI daemon stopped safely.")
