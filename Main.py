def traffic_signal(vehicle_count):

    if vehicle_count > 50:
        return "RED - STOP"

    elif vehicle_count > 20:
        return "YELLOW - WAIT"

    else:
        return "GREEN - GO"


count = int(input("Enter vehicle count: "))

status = traffic_signal(count)

print("Traffic Signal Status:", status)
