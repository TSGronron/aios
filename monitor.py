import os

print("=== AI OS Monitor ===")

print("\nCPU Count:")
print(os.cpu_count())

print("\nLoad Average:")
print(os.getloadavg())
