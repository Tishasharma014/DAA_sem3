
import json
import time

# Open the parcel data file
with open("data/parcels.json", "r") as file:
    data = json.load(file)

# Read vehicle capacity
capacity = data["vehicle_capacity"]

# Read all parcels
parcels = data["parcels"]

print("===================================")
print("       MINI-COURIER PLANNER")
print("===================================")

print("Vehicle Capacity:", capacity, "kg")
print("\nPARCEL DETAILS")
print("-----------------------------------")

for parcel in parcels:
    print("Parcel ID:", parcel["id"])
    print("Deadline:", parcel["deadline"])
    print("Weight:", parcel["weight"], "kg")
    print("Value:", parcel["value"])
    print("Destination:", parcel["destination"])
    print("-----------------------------------")

print("Total Parcels:", len(parcels))


# Merge Sort: Sort parcels by deadline

def merge_sort(parcels):
    if len(parcels) <= 1:
        return parcels

    middle = len(parcels) // 2

    left = merge_sort(parcels[:middle])
    right = merge_sort(parcels[middle:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i]["deadline"] <= right[j]["deadline"]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# Sort the parcels
start_time = time.perf_counter()

sorted_parcels = merge_sort(parcels)

end_time = time.perf_counter()

merge_sort_time = end_time - start_time
print("\nPARCELS SORTED BY DEADLINE")
print("-----------------------------------")

for parcel in sorted_parcels:
    print(parcel["id"], "-", parcel["deadline"])


# 0/1 Knapsack using Dynamic Programming

def knapsack(parcels, capacity):
    n = len(parcels)

    # Create a DP table
    dp = [[0 for _ in range(capacity + 1)]
          for _ in range(n + 1)]

    # Fill the DP table
    for i in range(1, n + 1):
        weight = parcels[i - 1]["weight"]
        value = parcels[i - 1]["value"]

        for w in range(capacity + 1):
            if weight <= w:
                dp[i][w] = max(
                    value + dp[i - 1][w - weight],
                    dp[i - 1][w]
                )
            else:
                dp[i][w] = dp[i - 1][w]

    # Find selected parcels
    selected = []
    w = capacity

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected.append(parcels[i - 1])
            w -= parcels[i - 1]["weight"]

    selected.reverse()

    return selected, dp[n][capacity]


# Run Knapsack
start_time = time.perf_counter()

selected_parcels, total_value = knapsack(parcels, capacity)

end_time = time.perf_counter()

knapsack_time = end_time - start_time

print("\nSELECTED PARCELS")
print("-----------------------------------")

total_weight = 0

for parcel in selected_parcels:
    print(parcel["id"], "- Value:", parcel["value"],
          "- Weight:", parcel["weight"], "kg")
    total_weight += parcel["weight"]

print("-----------------------------------")
print("Total Weight:", total_weight, "kg")
print("Total Value:", total_value)


# DIJKSTRA'S SHORTEST PATH ALGORITHM

import heapq

# Read graph data
with open("data/graph.json", "r") as file:
    graph = json.load(file)


def dijkstra(graph, start):
    distances = {}

    for location in graph:
        distances[location] = float("inf")

    distances[start] = 0

    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_location = heapq.heappop(
            priority_queue
        )

        if current_distance > distances[current_location]:
            continue

        for neighbor, distance in graph[current_location].items():
            new_distance = current_distance + distance

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbor)
                )

    return distances


# Test Dijkstra's algorithm
start_time = time.perf_counter()

shortest_distances = dijkstra(graph, "Warehouse")

end_time = time.perf_counter()

dijkstra_time = end_time - start_time

print("\nSHORTEST DISTANCES FROM WAREHOUSE")
print("-----------------------------------")

for location, distance in shortest_distances.items():
    print(location, ":", distance, "km")


# NEAREST NEIGHBOR ALGORITHM

def nearest_neighbor(graph, start, destinations):
    current = start
    unvisited = destinations.copy()

    route = [start]
    total_distance = 0

    while unvisited:
        distances = dijkstra(graph, current)

        nearest = min(
            unvisited,
            key=lambda location: distances[location]
        )

        total_distance += distances[nearest]

        current = nearest
        route.append(current)
        unvisited.remove(nearest)

    # Return to Warehouse
    distances = dijkstra(graph, current)
    total_distance += distances[start]
    route.append(start)

    return route, total_distance


# Get destinations of selected parcels
destinations = list(set(
    parcel["destination"] for parcel in selected_parcels
))

# Create delivery route
start_time = time.perf_counter()

route, route_distance = nearest_neighbor(
    graph, "Warehouse", destinations
)

end_time = time.perf_counter()

route_time = end_time - start_time

print("\nFINAL DELIVERY ROUTE")
print("-----------------------------------")

print(" -> ".join(route))
print("Total Route Distance:", route_distance, "km")
print("\nPERFORMANCE ANALYSIS")
print("-----------------------------------")

print("Merge Sort:", merge_sort_time, "seconds")
print("Knapsack:", knapsack_time, "seconds")
print("Dijkstra:", dijkstra_time, "seconds")
print("Route Planning:", route_time, "seconds")