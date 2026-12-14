import time

# Read the countdown duration in seconds.
my_time = int(input("enter the time in seconds: "))

# range(start, stop, step) counts down by one and excludes zero.
for x in range(my_time, 0, -1):
    # Modulo (%) keeps only the remaining seconds/minutes in each unit.
    seconds = x % 60
    minutes = int(x / 60) % 60
    hours = int(x / 3600)

    # The 02d format displays each time part using at least two digits.
    print(f"{hours:02d}.{minutes:02d}.{seconds:02d}")
    time.sleep(1)  # Pause for one second before the next countdown value.

print("TIMES UP!!!")