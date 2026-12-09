import sys

if len(sys.argv) < 2:
    print("用法：python3 units.py [速度 km/h]")
    sys.exit(1)

kmh = float(sys.argv[1])
print(f"{kmh/3.6} m/s")