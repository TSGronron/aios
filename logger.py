import time
import psutil

print("=== AI OS Logger Started ===")

try:
	while True:
		cpu = psutil.cpu_percent()
		memory = psutil.virtual_memory().percent

		log = (
			f"[{time.ctime()}]"
			f"CPU: {cpu}% | "
			f"Memory: {memory}%\n"
		)

		with open("system.log","a") as f:
			f.write(log)

		print(log.strip())

		time.sleep(10)

except KeyboardInterrupt:
	print("\nAI logger stopped safely.")
