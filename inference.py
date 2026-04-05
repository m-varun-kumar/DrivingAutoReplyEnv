
print("[START]")

class DrivingAutoReplyEnv:
    def __init__(self):
        self.state_data = None

    def reset(self):
        self.state_data = {
            "speed": 0,
            "motion": 0.0,
            "incoming_call": False
        }
        return self.state_data

    def state(self):
        return self.state_data

    def step(self, action):
        speed = self.state_data["speed"]
        call = self.state_data["incoming_call"]

        if call:
            if speed > 30 and action == 1:
                reward = 1.0
            elif speed > 30 and action == 0:
                reward = 0.0
            else:
                reward = 0.5
        else:
            reward = 0.5

        return self.state_data, reward, True


def easy_task(env):
    env.state_data = {"speed": 40, "motion": 0.5, "incoming_call": True}
    _, reward, _ = env.step(1)
    return reward

def medium_task(env):
    env.state_data = {"speed": 20, "motion": 0.7, "incoming_call": True}
    _, reward, _ = env.step(0)
    return reward

def hard_task(env):
    env.state_data = {"speed": 10, "motion": 0.2, "incoming_call": True}
    _, reward, _ = env.step(0)
    return reward


env = DrivingAutoReplyEnv()
env.reset()

tasks = [easy_task, medium_task, hard_task]

for i, task in enumerate(tasks):
    reward = task(env)
    print(f"[STEP] Task {i+1} Reward: {reward}")

print("[END]")
