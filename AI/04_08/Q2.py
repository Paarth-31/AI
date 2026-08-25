def solve_water_jug():
    jug4 = 0
    jug3 = 0
    steps = []

    def record_step(action):
        steps.append(f"{action} -> (4L Jug: {jug4}L, 3L Jug: {jug3}L)")

    record_step("Initial state")

    jug4 = 4
    record_step("Fill 4L jug")

    transfer = min(jug4, 3 - jug3)
    jug4 -= transfer
    jug3 += transfer
    record_step("Transfer 4L to 3L")

    jug3 = 0
    record_step("Empty 3L jug")

    transfer = min(jug4, 3 - jug3)
    jug4 -= transfer
    jug3 += transfer
    record_step("Transfer 4L to 3L")

    jug4 = 4
    record_step("Fill 4L jug")

    transfer = min(jug4, 3 - jug3)
    jug4 -= transfer
    jug3 += transfer
    record_step("Transfer 4L to 3L until full")

    print("Water Jug Problem Steps:")
    for step in steps:
        print(step)
    print(f"\nSuccess! The 4L jug now has {jug4}L of water.")

solve_water_jug()
