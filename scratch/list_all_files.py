import os

for root, dirs, files in os.walk('.'):
    for f in files:
        full_path = os.path.join(root, f)
        print(f"{full_path} - {os.path.getsize(full_path)} bytes")
