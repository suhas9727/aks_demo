import math
import time

print("Starting CPU load generator (square root calculations)...")

i = 1
while True:
# CPU intensive loop
    for _ in range(1000000):
        math.sqrt(i)
        i += 1

# Small sleep so pod does not completely freeze
    time.sleep(0.1)

