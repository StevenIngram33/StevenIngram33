# 🧠 Neural Network Agent

A **Deep Q-Network (DQN) agent** built entirely from scratch using only **NumPy** — no PyTorch, no TensorFlow, no external ML frameworks.

The agent learns to navigate a grid world environment through reinforcement learning, using a neural network as its brain to approximate the optimal action-value function.

## Architecture

```
┌─────────────────────────────────────────────────────┐
│                   DQN Agent                         │
│                                                     │
│  ┌──────────┐    ┌──────────────┐    ┌───────────┐  │
│  │ Policy   │    │   Replay     │    │  Target   │  │
│  │ Network  │◄───│   Buffer     │───►│  Network  │  │
│  │ (train)  │    │ (experience) │    │ (stable)  │  │
│  └──────────┘    └──────────────┘    └───────────┘  │
│       │                                     ▲       │
│       └──────── sync every N steps ─────────┘       │
└─────────────────────────────────────────────────────┘
         │                          ▲
         ▼ actions                  │ states, rewards
┌─────────────────────────────────────────────────────┐
│              Grid World Environment                 │
│                                                     │
│   +---+---+---+---+---+---+                         │
│   | A | . | . | X | . | . |   A = Agent (start)    │
│   | . | X | . | . | . | . |   G = Goal             │
│   | . | . | . | . | X | . |   X = Obstacle         │
│   | . | . | X | . | . | . |   . = Empty            │
│   | X | . | . | . | . | . |                         │
│   | . | . | . | . | . | G |   Actions: ↑ ↓ ← →    │
│   +---+---+---+---+---+---+                         │
└─────────────────────────────────────────────────────┘
```

## Project Structure

```
├── neural_network.py   # Multi-layer perceptron from scratch
├── agent.py            # DQN agent with replay buffer & target network
├── environment.py      # Grid world environment (Gym-like interface)
├── train.py            # Training script with CLI arguments
├── requirements.txt    # Dependencies (only numpy)
└── README.md           # This file
```

## Features

### Neural Network (`neural_network.py`)
- Fully connected layers with configurable architecture
- Activation functions: ReLU, Sigmoid, Tanh, Linear
- Loss functions: MSE, Huber
- Xavier / He weight initialization
- SGD optimizer with momentum
- Gradient clipping for training stability
- Model save/load (JSON format)

### Agent (`agent.py`)
- **Epsilon-greedy exploration** with configurable decay schedule
- **Experience replay buffer** for stable, decorrelated learning
- **Target network** with periodic hard updates for stable Q-targets
- Full DQN algorithm (Bellman equation-based TD learning)

### Environment (`environment.py`)
- Configurable grid size and obstacle density
- BFS validation ensures solvable grids
- Feature-based state encoding (position, goal delta, manhattan distance, obstacle detection)
- Gym-like `reset()` / `step()` / `render()` interface
- ASCII visualization

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Train the agent (default: 500 episodes)
python train.py

# Train with custom settings
python train.py --episodes 1000 --grid-size 8 --lr 0.001 --hidden 256 128

# Train and render the final evaluation
python train.py --episodes 500 --render

# Save the trained model
python train.py --episodes 500 --save model.json
```

## CLI Options

| Flag | Default | Description |
|------|---------|-------------|
| `--episodes` | 500 | Number of training episodes |
| `--grid-size` | 6 | Grid dimensions (rows × cols) |
| `--max-steps` | 100 | Max steps per episode |
| `--lr` | 0.001 | Learning rate |
| `--gamma` | 0.99 | Discount factor |
| `--batch-size` | 64 | Replay buffer sample size |
| `--buffer-size` | 10000 | Replay buffer capacity |
| `--target-update` | 50 | Target network sync interval |
| `--epsilon-start` | 1.0 | Initial exploration rate |
| `--epsilon-end` | 0.01 | Minimum exploration rate |
| `--epsilon-decay` | 0.995 | Epsilon decay per episode |
| `--hidden` | 128 64 | Hidden layer sizes |
| `--seed` | 42 | Random seed |
| `--render` | off | Render final evaluation |
| `--save` | None | Path to save model (.json) |
| `--eval-every` | 50 | Evaluation frequency |

## How It Works

1. **State**: The agent observes a feature vector (position, goal delta, distance, obstacle sensors)
2. **Action**: The policy network outputs Q-values for all 4 directions (↑↓←→)
3. **Exploration**: Epsilon-greedy — random actions early, learned actions later
4. **Learning**: Transitions are stored in a replay buffer; mini-batches are sampled to train the policy network using the Bellman equation
5. **Stability**: A target network provides stable Q-targets, updated periodically

## Example Output

```
============================================================
  Neural Network Agent — Training
============================================================

Episode |   Reward |  Avg(50) |       Loss |  Epsilon
------------------------------------------------------------
       1 |   -10.10 |   -10.10 |     0.0000 |   0.9950
      10 |    -5.30 |    -7.82 |     0.1234 |   0.9511
      50 |     2.40 |    -3.15 |     0.0456 |   0.7783
     100 |     6.80 |     1.24 |     0.0123 |   0.6050
     200 |     8.50 |     5.67 |     0.0045 |   0.3660
     500 |     9.10 |     8.34 |     0.0012 |   0.0100

============================================================
  Training Complete
============================================================
```

## Dependencies

**None.** This project uses only the Python standard library — no NumPy, no PyTorch, no TensorFlow. Every matrix operation, activation function, and backpropagation step is implemented from scratch in pure Python.

## License

MIT
