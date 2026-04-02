def grade_task(state):
    score = 0.0

    if state.get("opened"):
        score += 0.3
    if state.get("typed"):
        score += 0.3
    if state.get("submitted"):
        score += 0.4

    return min(score, 1.0)