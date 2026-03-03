"""
Deep Q-Network (DQN) Agent powered by a from-scratch neural network.

Zero external dependencies — pure Python standard library.

Features:
  - Epsilon-greedy exploration with decay
  - Experience replay buffer
  - Target network with periodic hard updates
  - Configurable hyperparameters
"""

import random
from collections import deque
from typing import Tuple, Optional, Dict, Any, List

from neural_network import NeuralNetwork, vec_argmax, vec_max, mat_copy

# Type aliases
Vector = List[float]
Matrix = List[Vector]


class ReplayBuffer:
    """Fixed-size circular buffer that stores experience tuples."""

    def __init__(self, capacity: int = 10_000):
        self.buffer: deque = deque(maxlen=capacity)

    def push(
        self,
        state: Vector,
        action: int,
        reward: float,
        next_state: Vector,
        done: bool,
    ) -> None:
        self.buffer.append((state[:], action, reward, next_state[:], done))

    def sample(self, batch_size: int) -> Tuple[Matrix, List[int], List[float], Matrix, List[float]]:
        batch = random.sample(list(self.buffer), batch_size)
        states = [t[0] for t in batch]
        actions = [t[1] for t in batch]
        rewards = [t[2] for t in batch]
        next_states = [t[3] for t in batch]
        dones = [1.0 if t[4] else 0.0 for t in batch]
        return states, actions, rewards, next_states, dones

    def __len__(self) -> int:
        return len(self.buffer)


class DQNAgent:
    """
    Agent that learns to act in a discrete-action environment using a
    neural-network Q-function (Deep Q-Learning).

    Maintains two networks:
      - policy_net: trained every step, used to select actions.
      - target_net: lagged copy for stable TD targets.
    """

    def __init__(
        self,
        state_dim: int,
        action_dim: int,
        hidden_layers: Optional[List[int]] = None,
        learning_rate: float = 1e-3,
        gamma: float = 0.99,
        epsilon_start: float = 1.0,
        epsilon_end: float = 0.01,
        epsilon_decay: float = 0.995,
        batch_size: int = 64,
        buffer_capacity: int = 10_000,
        target_update: int = 100,
        seed: Optional[int] = None,
    ):
        self.state_dim = state_dim
        self.action_dim = action_dim
        self.gamma = gamma
        self.epsilon = epsilon_start
        self.epsilon_end = epsilon_end
        self.epsilon_decay = epsilon_decay
        self.batch_size = batch_size
        self.target_update = target_update

        if seed is not None:
            random.seed(seed)

        if hidden_layers is None:
            hidden_layers = [128, 64]

        layer_sizes = [state_dim] + hidden_layers + [action_dim]
        activations = ["relu"] * len(hidden_layers) + ["linear"]

        self.policy_net = NeuralNetwork(
            layer_sizes=layer_sizes,
            activations=activations,
            loss="mse",
            learning_rate=learning_rate,
            momentum=0.9,
            grad_clip=5.0,
            seed=seed,
        )

        self.target_net = NeuralNetwork(
            layer_sizes=layer_sizes,
            activations=activations,
            loss="mse",
            learning_rate=learning_rate,
            momentum=0.0,
            seed=seed,
        )
        self._sync_target()

        self.replay_buffer = ReplayBuffer(capacity=buffer_capacity)
        self.train_steps = 0

    # ------------------------------------------------------------------
    # Action selection
    # ------------------------------------------------------------------

    def select_action(self, state: Vector, greedy: bool = False) -> int:
        """Epsilon-greedy action selection."""
        if not greedy and random.random() < self.epsilon:
            return random.randint(0, self.action_dim - 1)

        q_values = self.policy_net.predict([state])  # (1, action_dim)
        return vec_argmax(q_values[0])

    # ------------------------------------------------------------------
    # Learning
    # ------------------------------------------------------------------

    def store_transition(
        self,
        state: Vector,
        action: int,
        reward: float,
        next_state: Vector,
        done: bool,
    ) -> None:
        self.replay_buffer.push(state, action, reward, next_state, done)

    def train(self) -> Optional[float]:
        """
        Sample a mini-batch and perform one gradient step.
        Returns training loss, or None if buffer too small.
        """
        if len(self.replay_buffer) < self.batch_size:
            return None

        states, actions, rewards, next_states, dones = self.replay_buffer.sample(
            self.batch_size
        )

        # Current Q-values
        current_q = self.policy_net.forward(states)

        # Target Q-values
        next_q = self.target_net.predict(next_states)
        max_next_q = [vec_max(row) for row in next_q]

        # Bellman target
        target_q = mat_copy(current_q)
        for i in range(self.batch_size):
            td_target = rewards[i] + self.gamma * max_next_q[i] * (1.0 - dones[i])
            target_q[i][actions[i]] = td_target

        # Train
        loss = self.policy_net.train_step(states, target_q)

        self.train_steps += 1

        if self.train_steps % self.target_update == 0:
            self._sync_target()

        self.epsilon = max(self.epsilon_end, self.epsilon * self.epsilon_decay)

        return loss

    # ------------------------------------------------------------------
    # Internals
    # ------------------------------------------------------------------

    def _sync_target(self) -> None:
        self.target_net.set_parameters(self.policy_net.get_parameters())

    # ------------------------------------------------------------------
    # Persistence
    # ------------------------------------------------------------------

    def save(self, path: str) -> None:
        self.policy_net.save(path)

    def load(self, path: str) -> None:
        self.policy_net.load(path)
        self._sync_target()

    # ------------------------------------------------------------------
    # Info
    # ------------------------------------------------------------------

    def info(self) -> Dict[str, Any]:
        return {
            "state_dim": self.state_dim,
            "action_dim": self.action_dim,
            "epsilon": round(self.epsilon, 4),
            "buffer_size": len(self.replay_buffer),
            "train_steps": self.train_steps,
            "gamma": self.gamma,
        }

    def __repr__(self) -> str:
        return (
            f"DQNAgent(state_dim={self.state_dim}, action_dim={self.action_dim}, "
            f"epsilon={self.epsilon:.4f}, steps={self.train_steps})"
        )
