#!/usr/bin/env python3
"""
Training script for the Neural Network Agent.

Zero external dependencies — pure Python standard library.

Trains a DQN agent to navigate a grid world from start to goal.
"""

import argparse
import sys
import time

from environment import GridWorld
from agent import DQNAgent


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Train a Neural Network Agent")
    p.add_argument("--episodes", type=int, default=300, help="Number of training episodes")
    p.add_argument("--grid-size", type=int, default=5, help="Grid rows and columns")
    p.add_argument("--max-steps", type=int, default=50, help="Max steps per episode")
    p.add_argument("--lr", type=float, default=5e-3, help="Learning rate")
    p.add_argument("--gamma", type=float, default=0.95, help="Discount factor")
    p.add_argument("--batch-size", type=int, default=32, help="Replay batch size")
    p.add_argument("--buffer-size", type=int, default=5000, help="Replay buffer capacity")
    p.add_argument("--target-update", type=int, default=30, help="Target net sync interval")
    p.add_argument("--epsilon-start", type=float, default=1.0, help="Initial epsilon")
    p.add_argument("--epsilon-end", type=float, default=0.01, help="Final epsilon")
    p.add_argument("--epsilon-decay", type=float, default=0.99, help="Epsilon decay rate")
    p.add_argument("--hidden", type=int, nargs="+", default=[64, 32], help="Hidden layer sizes")
    p.add_argument("--seed", type=int, default=42, help="Random seed")
    p.add_argument("--render", action="store_true", help="Render final evaluation episode")
    p.add_argument("--save", type=str, default=None, help="Path to save trained model (.json)")
    p.add_argument("--eval-every", type=int, default=50, help="Evaluate every N episodes")
    return p.parse_args()


def evaluate(agent: DQNAgent, env: GridWorld, render: bool = False) -> float:
    """Run one greedy episode and return total reward."""
    state = env.reset()
    total_reward = 0.0
    if render:
        print(env.render())
        print()

    while not env.done:
        action = agent.select_action(state, greedy=True)
        next_state, reward, done, info = env.step(action)
        total_reward += reward
        state = next_state
        if render:
            print(f"  Action: {GridWorld.ACTIONS[action]}")
            print(env.render())
            print()

    return total_reward


def mean(values: list) -> float:
    return sum(values) / max(len(values), 1)


def train(args: argparse.Namespace) -> None:
    """Main training loop."""
    print("=" * 60)
    print("  Neural Network Agent — Training")
    print("=" * 60)

    env = GridWorld(
        rows=args.grid_size,
        cols=args.grid_size,
        obstacle_ratio=0.15,
        max_steps=args.max_steps,
        seed=args.seed,
    )
    print(f"\nEnvironment: {env}")
    print(env.render())
    print()

    agent = DQNAgent(
        state_dim=env.state_dim,
        action_dim=env.action_dim,
        hidden_layers=args.hidden,
        learning_rate=args.lr,
        gamma=args.gamma,
        epsilon_start=args.epsilon_start,
        epsilon_end=args.epsilon_end,
        epsilon_decay=args.epsilon_decay,
        batch_size=args.batch_size,
        buffer_capacity=args.buffer_size,
        target_update=args.target_update,
        seed=args.seed,
    )
    print(f"Agent: {agent}")
    print(agent.policy_net.summary())
    print()

    reward_history: list = []
    loss_history: list = []
    best_eval_reward = float("-inf")

    header = f"{'Episode':>8} | {'Reward':>8} | {'Avg(50)':>8} | {'Loss':>10} | {'Epsilon':>8}"
    print(header)
    print("-" * len(header))

    t0 = time.time()

    for episode in range(1, args.episodes + 1):
        state = env.reset()
        episode_reward = 0.0
        episode_loss = 0.0
        loss_count = 0

        while not env.done:
            action = agent.select_action(state)
            next_state, reward, done, info = env.step(action)
            agent.store_transition(state, action, reward, next_state, done)

            loss = agent.train()
            if loss is not None:
                episode_loss += loss
                loss_count += 1

            episode_reward += reward
            state = next_state

        reward_history.append(episode_reward)
        avg_loss = episode_loss / max(loss_count, 1)
        loss_history.append(avg_loss)

        avg_reward = mean(reward_history[-50:])
        if episode % 10 == 0 or episode == 1:
            print(
                f"{episode:>8} | {episode_reward:>8.2f} | {avg_reward:>8.2f} | "
                f"{avg_loss:>10.4f} | {agent.epsilon:>8.4f}"
            )

        if episode % args.eval_every == 0:
            eval_reward = evaluate(agent, env, render=False)
            if eval_reward > best_eval_reward:
                best_eval_reward = eval_reward
                if args.save:
                    agent.save(args.save)
            print(
                f"  -> Eval reward: {eval_reward:.2f}  "
                f"(best: {best_eval_reward:.2f})"
            )

    elapsed = time.time() - t0

    print("\n" + "=" * 60)
    print("  Training Complete")
    print("=" * 60)
    print(f"  Episodes:         {args.episodes}")
    print(f"  Time:             {elapsed:.1f}s")
    print(f"  Final epsilon:    {agent.epsilon:.4f}")
    print(f"  Best eval reward: {best_eval_reward:.2f}")
    print(f"  Final avg(50):    {mean(reward_history[-50:]):.2f}")
    print(f"  Agent info:       {agent.info()}")

    if args.save:
        agent.save(args.save)
        print(f"  Model saved to:   {args.save}")

    if args.render:
        print("\n" + "=" * 60)
        print("  Final Evaluation (greedy policy)")
        print("=" * 60 + "\n")
        final_reward = evaluate(agent, env, render=True)
        print(f"  Total reward: {final_reward:.2f}")


if __name__ == "__main__":
    args = parse_args()
    train(args)
