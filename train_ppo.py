# train_ppo.py

import gymnasium as gym

from stable_baselines3 import PPO
from stable_baselines3.common.env_checker import check_env
import numpy as np


def main():

    # Small continuous-control environment
    env = gym.make("Pendulum-v1")

    # Optional sanity check
    check_env(env.unwrapped)

    model = PPO(
        policy="MlpPolicy",
        env=env,
        learning_rate=2e-4,
        n_steps=2048,
        batch_size=128,
        n_epochs=20,
        gamma=0.99,
        gae_lambda=0.95,
        clip_range=0.1,
        ent_coef=0.01,
        verbose=1,
    )

    # Train
    model.learn(total_timesteps=500_000)

    # Save
    model.save("ppo_pendulum")

    print("Training complete")

    ep_r = []
    for ep in range(0, 10):
        obs, info = env.reset()
        ep_reward = 0

        for _ in range(500):

            action, _ = model.predict(obs, deterministic=True)

            obs, reward, terminated, truncated, info = env.step(action)
            ep_reward = ep_reward + reward

            env.render()

            if terminated or truncated:
                obs, info = env.reset()

        ep_r.append(ep_reward)
    print("Avg Reward :", np.mean(ep_r))
    env.close()


if __name__ == "__main__":
    main()