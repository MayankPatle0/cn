"""
Program: Simulation of Distance Vector Routing Algorithm

Aim: To find the shortest distance and next hop from every node
     to every other node using the Distance Vector (Bellman-Ford) method.
"""

INF = 999  # Represents no direct link


def print_table(dist, n, iteration):
    print(f"\n----- Distance Table after Iteration {iteration} -----")
    print("     " + "".join(f"N{j:<4}" for j in range(n)))

    for i in range(n):
        row = f"N{i:<3}"

        for j in range(n):
            row += " INF " if dist[i][j] >= INF else f"{dist[i][j]:<5}"

        print(row)


def distance_vector_routing(cost):
    n = len(cost)

    dist = [row[:] for row in cost]  # Initial distance table

    next_hop = [
        [j if cost[i][j] < INF and i != j else -1
         for j in range(n)]
        for i in range(n)
    ]

    iteration = 0
    print_table(dist, n, iteration)

    updated = True

    while updated:
        updated = False
        iteration += 1

        for i in range(n):
            for k in range(n):
                for j in range(n):
                    if cost[i][j] < INF and dist[j][k] < INF:
                        new_dist = cost[i][j] + dist[j][k]

                        if new_dist < dist[i][k]:
                            dist[i][k] = new_dist
                            next_hop[i][k] = j
                            updated = True

        if updated:
            print_table(dist, n, iteration)

    print(f"\nConverged after {iteration} iteration(s).")

    print("\n===== Final Routing Tables =====")

    for i in range(n):
        print(f"\nRouting Table of Router N{i}")
        print(f"{'Destination':<15}{'Cost':<10}{'NextHop':<10}")

        for j in range(n):
            if i == j:
                continue

            if dist[i][j] >= INF:
                print(f"{j:<15}{'INF':<10}{'-':<10}")
            else:
                print(f"{j:<15}{dist[i][j]:<10}N{next_hop[i][j]:<9}")


def main():
    n = int(input("Enter number of nodes (routers): "))

    print(f"Enter the cost matrix (enter {INF} for no direct link):")

    cost = []

    for i in range(n):
        row = []

        for j in range(n):
            val = int(input(f"Cost[{i}][{j}]: "))
            row.append(0 if i == j else val)

        cost.append(row)

    distance_vector_routing(cost)


if __name__ == "__main__":
    main()