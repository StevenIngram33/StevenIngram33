# Neural Network Agent

A flexible and powerful neural network agent implementation in Python. This agent can learn from data and make intelligent decisions using a feedforward neural network with backpropagation.

## Features

- Fully customizable neural network architecture
- Multiple activation functions (sigmoid, tanh, ReLU)
- Support for both classification and regression tasks
- Mini-batch gradient descent training
- Model persistence (save/load functionality)
- Built-in evaluation metrics
- Decision-making capabilities for agent-based applications
- Pure NumPy implementation (no heavy dependencies)

## Architecture

The `NeuralNetworkAgent` class implements:
- **Forward propagation** through customizable layers
- **Backpropagation** for learning
- **Gradient descent optimization** with configurable learning rate
- **Activation functions**: sigmoid, tanh, ReLU
- **Training history** tracking
- **Model serialization** to JSON

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## Quick Start

### Basic XOR Problem

```python
from neural_network_agent import NeuralNetworkAgent
import numpy as np

# Training data
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([[0], [1], [1], [0]])

# Create agent
agent = NeuralNetworkAgent(
    layer_sizes=[2, 4, 1],
    learning_rate=0.5,
    activation='sigmoid'
)

# Train
agent.train(X, y, epochs=2000)

# Predict
predictions = agent.predict(X)
print(predictions)
```

## Examples

### 1. Basic Usage (XOR Problem)

Run the built-in example:

```bash
python neural_network_agent.py
```

This demonstrates solving the XOR problem, a classic non-linear classification task.

### 2. Multi-Class Classification

```bash
python example_classification.py
```

This example shows:
- Multi-class classification on spiral dataset
- Deeper network architecture with multiple hidden layers
- Training and test set evaluation
- Decision-making for classification tasks

### 3. Reinforcement Learning

```bash
python example_reinforcement_learning.py
```

This example demonstrates:
- Using the agent in a reinforcement learning environment
- Simple pole-balancing task
- Policy gradient approach
- Sequential decision-making

## API Reference

### Creating an Agent

```python
agent = NeuralNetworkAgent(
    layer_sizes=[input_size, hidden1, hidden2, output_size],
    learning_rate=0.01,
    activation='relu'
)
```

**Parameters:**
- `layer_sizes`: List of integers defining the network architecture
  - Example: `[4, 16, 8, 3]` = 4 inputs, 16 neurons (layer 1), 8 neurons (layer 2), 3 outputs
- `learning_rate`: Learning rate for gradient descent (default: 0.01)
- `activation`: Activation function - 'sigmoid', 'tanh', or 'relu' (default: 'sigmoid')

### Training

```python
agent.train(
    X,              # Training data (n_samples, n_features)
    y,              # Training labels (n_samples, n_outputs)
    epochs=1000,    # Number of training iterations
    verbose=True,   # Print training progress
    batch_size=32   # Mini-batch size (None for full batch)
)
```

### Making Predictions

```python
# Get predictions
predictions = agent.predict(X)

# Make a decision (returns argmax of output)
action = agent.decide(state)
```

### Evaluation

```python
metrics = agent.evaluate(X_test, y_test)
# Returns: {'mse': ..., 'rmse': ..., 'accuracy': ...}
```

### Saving and Loading

```python
# Save agent
agent.save('my_agent.json')

# Load agent
loaded_agent = NeuralNetworkAgent.load('my_agent.json')
```

## Use Cases

### 1. Classification Tasks
- Pattern recognition
- Image classification (with feature extraction)
- Sentiment analysis
- Multi-class prediction

### 2. Regression Tasks
- Value prediction
- Function approximation
- Time series forecasting

### 3. Agent-Based Systems
- Game AI
- Reinforcement learning
- Autonomous decision-making
- Control systems

### 4. Research and Education
- Learning neural network fundamentals
- Experimenting with architectures
- Understanding backpropagation
- Prototyping ML solutions

## Architecture Examples

**Simple binary classifier:**
```python
layer_sizes=[10, 8, 1]  # 10 inputs, 8 hidden neurons, 1 output
```

**Multi-class classifier:**
```python
layer_sizes=[20, 16, 16, 5]  # 20 inputs, 2 hidden layers, 5 classes
```

**Deep network:**
```python
layer_sizes=[100, 64, 32, 16, 10]  # 100 inputs, 3 hidden layers, 10 outputs
```

## Tips for Best Results

1. **Normalize your data**: Scale inputs to [0, 1] or standardize to mean=0, std=1
2. **Choose appropriate activation**:
   - ReLU: Good default choice, faster training
   - Tanh: For centered data around zero
   - Sigmoid: For binary classification, outputs in [0, 1]
3. **Tune learning rate**: Start with 0.01-0.1, adjust based on convergence
4. **Use mini-batches**: More stable than full batch, faster than single samples
5. **Monitor loss**: Ensure it's decreasing during training
6. **Experiment with architecture**: More neurons/layers for complex problems

## Limitations

- Pure NumPy implementation (not GPU-accelerated)
- No advanced optimizers (Adam, RMSprop, etc.)
- No regularization (dropout, L2) built-in
- Best suited for small to medium-sized problems
- For production systems, consider TensorFlow/PyTorch

## License

This project is open source and available for educational and research purposes.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for improvements.
