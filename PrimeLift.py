def main():
    # Program header
    print("PrimeLift Bench Max Tracker")

    # Stored data for all logged sets
    weights = []  # list of weights (lbs) for valid sets
    reps = []  # list of reps for valid sets
    total_reps = 0  # running total of reps
    total_volume = 0.0  # running total of volume (weight * reps)
    heaviest_weight = 0.0  # weight of the heaviest valid set
    heaviest_reps = 0  # reps corresponding to the heaviest set
    estimated_max = 0

    # Ask how many sets the user will log
    set_count = 0

    while True:
        set_count_raw = input("How many sets are you logging today? ").strip()

        try:
            set_count = int(set_count_raw)

            if set_count > 0:
                break
            else:
                print("Error: sets must be more than 0")

        except ValueError:
            print("Error: sets must be a number")

    # Loop over each set and collect weight + reps
    for i in range(1, set_count + 1):
        w_raw = input(f"Enter weight for set {i} (lbs): ").strip()
        r_raw = input(f"Enter reps for set {i}: ").strip()

        try:
            w = float(w_raw)
            r = int(r_raw)
        except ValueError:
            print("Error: weight/reps must be numbers, skipping this set")
            continue

        if w <= 0 or r <= 0:
            # Skip non-positive entries
            print("Error: weight/reps must be positive, skipping this set")
            continue

        # Save valid set data
        weights.append(w)
        reps.append(r)
        total_reps += r
        total_volume += w * r

        # Track the single heaviest set for the max estimate
        if w > heaviest_weight:
            heaviest_weight = w
            heaviest_reps = r

    # Estimate 1RM using a simple formula and round to nearest integer
    if weights:
        estimated_max = int(round(heaviest_weight * (1 + heaviest_reps / 30)))
    else:
        estimated_max = 0

    # Display summary
    print(f"\nTotal Sets: {len(weights)}")
    print(f"Total Reps: {total_reps}")
    print(f"Total Volume: {total_volume}")
    print(f"Estimated Bench Max: {estimated_max}")

    # comparison to previous max
    prev_raw = input("\nEnter your previous max (or press Enter to skip): ").strip()
    if prev_raw != "":
        try:
            prev_max = float(prev_raw)

            if estimated_max > prev_max:
                print(
                    "You've increased your bench max. Keep up the progress! Prime Lifter."
                )
            else:
                print("Keep training, Prime Lifter.")
        except ValueError:
            print("Previous max not recognized as a number. Skipping comparison.")


if __name__ == "__main__":
    main()
