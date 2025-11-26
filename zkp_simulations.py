import random

def simulate_zkp(trials=20, knows_password=True):
    """
    Simulate the Ali Baba cave ZKP for a given number of trials.
    :param trials: number of challenge rounds
    :param knows_password: True for honest prover, False for malicious prover
    """
    success_count = 0

    for _ in range(trials):
        # Prover picks a random path to enter
        path_entered = random.choice(['A', 'B'])

        # Verifier chooses a random challenge
        challenge = random.choice(['A', 'B'])

        if knows_password:
            # Honest prover can always comply with Bob's challenge
            success = True
        else:
            # Malicious prover can only succeed by lucky guess
            success = (path_entered == challenge)

        if success:
            success_count += 1

    # Calculate success probability across the trials
    success_probability = success_count / trials

    print("====================================")
    print(f"Trials: {trials}")
    print(f"Knows password: {knows_password}")
    print(f"Successful responses: {success_count}/{trials}")
    print(f"Estimated success probability: {success_probability:.3f}")
    print("====================================")
if __name__ == "__main__":
    # Honest prover
    simulate_zkp(trials=20, knows_password=True)

    # Malicious prover
    simulate_zkp(trials=20, knows_password=False)

