def get_progress(state):
    progress = 0

    if state.get("opened"):
        progress += 30
    if state.get("typed"):
        progress += 30
    if state.get("submitted"):
        progress += 40

    return progress


def calculate_reward(progress):
    return progress / 100