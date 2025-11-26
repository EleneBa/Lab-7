import random

def simulate_zkp(trials=20, knows_password=True):
    """
    Ali Baba Cave ZKP simulation.
    trials: number of challenge rounds
    knows_password: True for honest prover, False for malicious prover
    """
    success_count = 0

    for _ in range(trials):
        path_entered = random.choice(['A', 'B'])
        challenge = random.choice(['A', 'B'])

        if knows_password:
            success = True
        else:
            success = (path_entered == challenge)

        if success:
            success_count += 1

    success_probability = success_count / trials

    print("====================================")
    print(f"Trials: {trials}")
    print(f"Knows password: {knows_password}")
    print(f"Successful responses: {success_count}/{trials}")
    print(f"Estimated success probability: {success_probability:.3f}")
    print("====================================")


if __name__ == "__main__":
    simulate_zkp(trials=20, knows_password=True)
    simulate_zkp(trials=20, knows_password=False)
