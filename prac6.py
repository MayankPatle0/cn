import random

MAX_STATIONS = 10


def simulate_csma_cd(n, seed=None):
    if seed is not None:
        random.seed(seed)

    # Step 1: Assign each station a random "ready time"
    ready_time = [random.randint(0, 5) for _ in range(n)]
    transmitted = [False] * n
    attempts = [0] * n
    collision_count = 0

    print("Enter number of stations:", n)

    for i in range(n):
        print(f"Station {i + 1} ready at time slot {ready_time[i]}")

    time = 0
    completed = 0

    print("\n--- Simulation start ---")

    while completed < n and time < 50:

        # Step 2: Find all stations ready at this time slot
        candidates = [
            i for i in range(n)
            if not transmitted[i] and ready_time[i] <= time
        ]

        if len(candidates) == 1:
            # Step 3: Only one station wants the channel -> success
            st = candidates[0]
            transmitted[st] = True
            completed += 1

            print(
                f"Time {time:2d}: Station {st + 1} "
                f"senses idle channel and transmits successfully."
            )

        elif len(candidates) > 1:
            # Step 4: Two or more stations together -> collision
            names = " ".join(str(c + 1) for c in candidates)

            print(
                f"Time {time:2d}: Collision detected between stations: "
                f"{names}"
            )
            print("  Jam signal sent to all stations.")

            collision_count += 1

            # Step 5: Binary exponential back-off
            # for every colliding station
            for st in candidates:
                attempts[st] += 1

                k = min(attempts[st], 10)
                max_backoff = (2 ** k) - 1
                backoff = random.randint(1, max_backoff)

                ready_time[st] = time + backoff

                print(
                    f"  Station {st + 1} backs off for {backoff} slot(s), "
                    f"retries at time {ready_time[st]} "
                    f"(attempt {attempts[st]})"
                )

        time += 1

    print("\n--- Simulation end ---")
    print(f"Total collisions occurred : {collision_count}")
    print(f"Total time slots used     : {time}")
    print(f"All {n} stations transmitted successfully.")


if __name__ == "__main__":
    num_stations = int(input("Enter number of stations: ") or 4)
    simulate_csma_cd(num_stations)