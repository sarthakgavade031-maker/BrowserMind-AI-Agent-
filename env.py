from reward import calculate_reward, get_progress

VALID_ACTIONS = ["click", "type", "scroll", "submit", "noop"]

class BrowserEnv:
    def __init__(self):
        self.state = {}
        self.done = False
        self.retries = 0
        self.max_retries = 3

    def reset(self):
        self.state = {
            "opened": False,
            "typed": False,
            "submitted": False
        }
        self.done = False
        self.retries = 0
        return self.state

    def validate_action(self, action):
        return any(action.startswith(a) for a in VALID_ACTIONS)

    def step(self, action):
        if not self.validate_action(action):
            return self.state, -0.2, False, {"error": "invalid action"}

        try:
            if "click" in action:
                self.state["opened"] = True

            if "type" in action:
                self.state["typed"] = True

            if "submit" in action:
                self.state["submitted"] = True
                self.done = True

            progress = get_progress(self.state)
            reward = calculate_reward(progress)

            return self.state, reward, self.done, {}

        except Exception as e:
            if self.retries < self.max_retries:
                self.retries += 1
                return self.state, -0.1, False, {"retry": True}

            return self.state, -0.5, False, {"error": str(e)}

    def get_state(self):
        return self.state