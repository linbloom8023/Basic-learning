import sys

if len(sys.argv) < 2:
    print("Usage: python3 units.py <speed(km/h)>")
    sys.exit(1)

speed = float(sys.argv[1])
print(f"speed: {speed / 3.6:.2f} m/s")
