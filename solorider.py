def manhattan_distance(x1, y1, x2, y2):
    return abs(x1 - x2) + abs(y1 - y2)

def assign_vehicles(passengers, vehicles):
    # Sort the passengers by name to prioritize them
    passengers.sort(key=lambda x: x[0])
    # Sort vehicles lexicographically by their ids
    vehicles.sort(key=lambda x: x[0])
    total_distance = 0
    for passenger_name, px, py in passengers:
        min_distance = float('inf')
        chosen_vehicle = None
        for i, (vehicle_id, vx, vy) in enumerate(vehicles):
            if vehicle_id is not None:  # Check if the vehicle is idle
                distance = manhattan_distance(px, py, vx, vy)
                if distance < min_distance or (distance == min_distance and vehicle_id < chosen_vehicle):
                    min_distance = distance
                    chosen_vehicle = vehicle_id
                    chosen_index = i
        # Assign the vehicle and mark it as non-idle
        vehicles[chosen_index] = (None, vx, vy)
        total_distance += min_distance
    return total_distance

# Read input
N, M = map(int, input().split())
passengers = [input().split() for _ in range(N)]
vehicles = [input().split() for _ in range(M)]

# Convert input to the correct format
passengers = [(name, int(x), int(y)) for name,x,y, in passengers]
vehicles = [(vid, int(x), int(y)) for vid, x, y in vehicles]

# Calculate the result
min_distance = assign_vehicles(passengers, vehicles)
print(min_distance,end="")
