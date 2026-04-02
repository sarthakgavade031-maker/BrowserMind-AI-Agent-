class BrowserGymEnv:
    def __init__(self):
        self.state = {}
        self.done = False

    def reset(self):
        self.state = {
            "goal": "Search AI on Google",
            "opened": False,
            "typed": False,
            "submitted": False
        }
        self.done = False
        return self.state

    def step(self, action):
        reward = 0

        if "click" in action:
            self.state["opened"] = True
            reward += 0.3

        elif "type" in action:
            self.state["typed"] = True
            reward += 0.3

        elif "submit" in action:
            self.state["submitted"] = True
            reward += 0.4
            self.done = True

        return self.state, reward, self.done, {}