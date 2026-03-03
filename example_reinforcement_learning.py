"""
Reinforcement Learning Example using Neural Network Agent

This example demonstrates using the neural network agent in a simple
reinforcement learning environment (CartPole-like scenario).
"""

import numpy as np
from neural_network_agent import NeuralNetworkAgent


class SimpleEnvironment:
    """
    A simple 1D environment where an agent needs to balance a pole.

    State: [position, velocity, angle, angular_velocity]
    Actions: 0 (move left), 1 (do nothing), 2 (move right)
    """

    def __init__(self):
        self.reset()

    def reset(self):
        """Reset environment to initial state."""
        self.position = 0.0
        self.velocity = 0.0
        self.angle = np.random.uniform(-0.1, 0.1)
        self.angular_velocity = 0.0
        self.steps = 0
        return self.get_state()

    def get_state(self):
        """Get current state."""
        return np.array([self.position, self.velocity, self.angle, self.angular_velocity])

    def step(self, action):
        """
        Take an action and return next state, reward, and done flag.

        Args:
            action: 0 (left), 1 (nothing), 2 (right)

        Returns:
            state, reward, done
        """
        # Apply force based on action
        force = (action - 1) * 0.1  # -0.1, 0, or 0.1

        # Simple physics simulation
        self.angular_velocity += -0.1 * np.sin(self.angle) + force
        self.angle += self.angular_velocity * 0.1

        self.velocity += force
        self.position += self.velocity * 0.1

        self.steps += 1

        # Check if episode is done
        done = (
            abs(self.angle) > 0.5 or  # Pole fell
            abs(self.position) > 2.0 or  # Cart went too far
            self.steps >= 200  # Max steps
        )

        # Reward: +1 for staying upright, -10 for falling
        if done and self.steps < 200:
            reward = -10.0
        else:
            reward = 1.0

        return self.get_state(), reward, done


def collect_experience(agent, env, num_episodes=10):
    """Collect experience data from the environment."""
    states = []
    actions = []
    rewards = []

    for episode in range(num_episodes):
        state = env.reset()
        episode_reward = 0

        while True:
            # Agent decides action
            action = agent.decide(state)

            # Store state and action
            states.append(state)

            # One-hot encode action
            action_onehot = np.zeros(3)
            action_onehot[action] = 1.0
            actions.append(action_onehot)

            # Take action
            next_state, reward, done = env.step(action)
            rewards.append(reward)
            episode_reward += reward

            state = next_state

            if done:
                break

    return np.array(states), np.array(actions), np.array(rewards)


def compute_discounted_rewards(rewards, gamma=0.95):
    """Compute discounted cumulative rewards."""
    discounted = np.zeros_like(rewards)
    running_sum = 0

    for t in reversed(range(len(rewards))):
        running_sum = running_sum * gamma + rewards[t]
        discounted[t] = running_sum

    # Normalize
    discounted = (discounted - np.mean(discounted)) / (np.std(discounted) + 1e-8)
    return discounted


def main():
    print("=" * 70)
    print("Neural Network Agent - Reinforcement Learning Example")
    print("=" * 70)

    # Create environment
    env = SimpleEnvironment()

    # Create agent
    print("\nCreating neural network agent...")
    print("Architecture: [4, 16, 8, 3]")
    print("  - Input layer: 4 state features")
    print("  - Hidden layer 1: 16 neurons")
    print("  - Hidden layer 2: 8 neurons")
    print("  - Output layer: 3 actions")

    agent = NeuralNetworkAgent(
        layer_sizes=[4, 16, 8, 3],
        learning_rate=0.01,
        activation='tanh'
    )

    # Training loop
    print("\n" + "=" * 70)
    print("Training the agent using policy gradient approach...")
    print("=" * 70)

    num_iterations = 20
    episodes_per_iteration = 10

    for iteration in range(num_iterations):
        # Collect experience
        states, actions, rewards = collect_experience(agent, env, episodes_per_iteration)

        # Compute discounted rewards
        discounted_rewards = compute_discounted_rewards(rewards)

        # Weight actions by rewards (simple policy gradient)
        weighted_actions = actions * discounted_rewards.reshape(-1, 1)

        # Train agent
        agent.train(states, weighted_actions, epochs=5, verbose=False, batch_size=32)

        # Evaluate
        avg_reward = np.sum(rewards) / episodes_per_iteration
        print(f"Iteration {iteration + 1}/{num_iterations} | "
              f"Avg Reward: {avg_reward:.2f} | "
              f"Total Steps: {len(states)}")

    # Test the trained agent
    print("\n" + "=" * 70)
    print("Testing trained agent...")
    print("=" * 70)

    test_episodes = 5
    for episode in range(test_episodes):
        state = env.reset()
        total_reward = 0
        steps = 0

        states_visited = []
        actions_taken = []

        while True:
            action = agent.decide(state)
            states_visited.append(state.copy())
            actions_taken.append(action)

            state, reward, done = env.step(action)
            total_reward += reward
            steps += 1

            if done:
                break

        action_names = ['LEFT', 'STAY', 'RIGHT']
        actions_str = ' -> '.join([action_names[a] for a in actions_taken[:10]])
        if len(actions_taken) > 10:
            actions_str += '...'

        print(f"\nTest Episode {episode + 1}:")
        print(f"  Steps survived: {steps}")
        print(f"  Total reward: {total_reward:.1f}")
        print(f"  Actions: {actions_str}")

    # Save the trained agent
    print("\n" + "=" * 70)
    agent.save('rl_agent.json')

    # Demonstrate decision making
    print("\n" + "=" * 70)
    print("Agent Decision Examples:")
    print("=" * 70)

    test_states = [
        np.array([0.0, 0.0, -0.2, 0.0]),  # Pole leaning left
        np.array([0.0, 0.0, 0.2, 0.0]),   # Pole leaning right
        np.array([0.0, 0.0, 0.0, 0.0]),   # Perfectly balanced
    ]

    action_names = ['LEFT', 'STAY', 'RIGHT']

    for i, state in enumerate(test_states):
        decision = agent.decide(state)
        prediction = agent.predict(state.reshape(1, -1))[0]

        print(f"\nState {i + 1}: pos={state[0]:.2f}, vel={state[1]:.2f}, "
              f"angle={state[2]:.2f}, ang_vel={state[3]:.2f}")
        print(f"  Decision: {action_names[decision]}")
        print(f"  Action scores: LEFT={prediction[0]:.3f}, "
              f"STAY={prediction[1]:.3f}, RIGHT={prediction[2]:.3f}")

    print("\n" + "=" * 70)
    print("Reinforcement learning example completed!")
    print("=" * 70)


if __name__ == "__main__":
    main()
