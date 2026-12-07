def simulate_password_check(sample_password, guesses):
    print("\nBrute-Force Simulation")
    print("----------------------")

    for attempt, guess in enumerate(guesses, start=1):
        print(f"Attempt {attempt}: Checking '{guess}'")

        if guess == sample_password:
            print("\nMatch found in simulation!")
            print("Total attempts:", attempt)
            return

    print("\nNo match found in the sample list.")


if __name__ == "__main__":
    dummy_password = "Cyber123"
    sample_guesses = [
        "password",
        "admin123",
        "Python123",
        "Cyber123",
        "Secure456"
    ]

    simulate_password_check(dummy_password, sample_guesses)
