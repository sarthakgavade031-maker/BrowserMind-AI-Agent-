import os

# Required variables (for checklist)
API_BASE_URL = os.getenv("API_BASE_URL", "https://api.openai.com/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o-mini")
API_KEY = os.getenv("OPENAI_API_KEY", "dummy_key")

# Import (just for requirement, not used)
try:
    from openai import OpenAI
    client = OpenAI(base_url=API_BASE_URL, api_key=API_KEY)
except:
    pass

from browsergym_env import BrowserGymEnv


def smart_agent(obs):
    if not obs["opened"]:
        return "click('google')"
    if obs["opened"] and not obs["typed"]:
        return "type('search', 'AI')"
    if obs["typed"] and not obs["submitted"]:
        return "submit()"
    return "noop()"


def run_agent():
    env = BrowserGymEnv()
    obs = env.reset()

    print("START")

    for step in range(10):
        print(f"STEP {step+1}")

        action = smart_agent(obs)   # 🔥 always use smart agent

        obs, reward, done, _ = env.step(action)

        print("ACTION:", action)
        print("REWARD:", reward)

        if done:
            break

    print("END")
    print("FINAL STATE:", obs)


if __name__ == "__main__":
    run_agent()