"""
Neural Network Agent

A simple feedforward neural network agent that can learn from data
and make predictions/decisions based on its learned patterns.
"""

import numpy as np
import json
from typing import List, Tuple, Optional


class NeuralNetworkAgent:
    """
    A feedforward neural network agent with backpropagation learning.

    This agent can be trained on data and used to make decisions or predictions.
    It supports customizable architecture and activation functions.
    """

    def __init__(self, layer_sizes: List[int], learning_rate: float = 0.01,
                 activation: str = 'sigmoid'):
        """
        Initialize the neural network agent.

        Args:
            layer_sizes: List of integers representing the number of neurons in each layer
                        e.g., [4, 8, 8, 3] for input=4, hidden1=8, hidden2=8, output=3
            learning_rate: Learning rate for gradient descent
            activation: Activation function ('sigmoid', 'tanh', or 'relu')
        """
        self.layer_sizes = layer_sizes
        self.learning_rate = learning_rate
        self.activation_name = activation

        # Initialize weights and biases
        self.weights = []
        self.biases = []

        for i in range(len(layer_sizes) - 1):
            # He initialization for better convergence
            w = np.random.randn(layer_sizes[i], layer_sizes[i + 1]) * np.sqrt(2.0 / layer_sizes[i])
            b = np.zeros((1, layer_sizes[i + 1]))
            self.weights.append(w)
            self.biases.append(b)

        # Set activation functions
        self._set_activation_functions()

        # Training history
        self.loss_history = []

    def _set_activation_functions(self):
        """Set activation function and its derivative based on the chosen type."""
        if self.activation_name == 'sigmoid':
            self.activation = lambda x: 1 / (1 + np.exp(-np.clip(x, -500, 500)))
            self.activation_derivative = lambda x: x * (1 - x)
        elif self.activation_name == 'tanh':
            self.activation = lambda x: np.tanh(x)
            self.activation_derivative = lambda x: 1 - x ** 2
        elif self.activation_name == 'relu':
            self.activation = lambda x: np.maximum(0, x)
            self.activation_derivative = lambda x: (x > 0).astype(float)
        else:
            raise ValueError(f"Unknown activation: {self.activation_name}")

    def forward(self, X: np.ndarray) -> Tuple[List[np.ndarray], List[np.ndarray]]:
        """
        Forward propagation through the network.

        Args:
            X: Input data of shape (n_samples, n_features)

        Returns:
            Tuple of (activations, pre_activations) for each layer
        """
        activations = [X]
        pre_activations = []

        current_activation = X

        for i, (w, b) in enumerate(zip(self.weights, self.biases)):
            z = np.dot(current_activation, w) + b
            pre_activations.append(z)

            # Use activation for all layers except potentially the output
            if i < len(self.weights) - 1:
                a = self.activation(z)
            else:
                # Output layer uses activation too (can be modified for regression)
                a = self.activation(z)

            activations.append(a)
            current_activation = a

        return activations, pre_activations

    def backward(self, X: np.ndarray, y: np.ndarray,
                 activations: List[np.ndarray],
                 pre_activations: List[np.ndarray]) -> List[Tuple[np.ndarray, np.ndarray]]:
        """
        Backward propagation to compute gradients.

        Args:
            X: Input data
            y: Target labels
            activations: Activations from forward pass
            pre_activations: Pre-activation values from forward pass

        Returns:
            List of (weight_gradients, bias_gradients) for each layer
        """
        m = X.shape[0]
        gradients = []

        # Output layer error
        delta = activations[-1] - y

        # Backpropagate through layers
        for i in range(len(self.weights) - 1, -1, -1):
            # Compute gradients
            dw = np.dot(activations[i].T, delta) / m
            db = np.sum(delta, axis=0, keepdims=True) / m
            gradients.insert(0, (dw, db))

            # Propagate error to previous layer
            if i > 0:
                delta = np.dot(delta, self.weights[i].T) * self.activation_derivative(activations[i])

        return gradients

    def update_weights(self, gradients: List[Tuple[np.ndarray, np.ndarray]]):
        """Update weights using computed gradients."""
        for i, (dw, db) in enumerate(gradients):
            self.weights[i] -= self.learning_rate * dw
            self.biases[i] -= self.learning_rate * db

    def train(self, X: np.ndarray, y: np.ndarray, epochs: int = 1000,
              verbose: bool = True, batch_size: Optional[int] = None):
        """
        Train the neural network agent.

        Args:
            X: Training data of shape (n_samples, n_features)
            y: Training labels of shape (n_samples, n_outputs)
            epochs: Number of training epochs
            verbose: Whether to print training progress
            batch_size: Batch size for mini-batch gradient descent (None for full batch)
        """
        n_samples = X.shape[0]

        for epoch in range(epochs):
            if batch_size is None:
                # Full batch gradient descent
                activations, pre_activations = self.forward(X)
                gradients = self.backward(X, y, activations, pre_activations)
                self.update_weights(gradients)

                # Calculate loss
                loss = np.mean((activations[-1] - y) ** 2)
            else:
                # Mini-batch gradient descent
                indices = np.random.permutation(n_samples)
                epoch_loss = 0
                n_batches = 0

                for start_idx in range(0, n_samples, batch_size):
                    end_idx = min(start_idx + batch_size, n_samples)
                    batch_indices = indices[start_idx:end_idx]

                    X_batch = X[batch_indices]
                    y_batch = y[batch_indices]

                    activations, pre_activations = self.forward(X_batch)
                    gradients = self.backward(X_batch, y_batch, activations, pre_activations)
                    self.update_weights(gradients)

                    batch_loss = np.mean((activations[-1] - y_batch) ** 2)
                    epoch_loss += batch_loss
                    n_batches += 1

                loss = epoch_loss / n_batches

            self.loss_history.append(loss)

            if verbose and (epoch % 100 == 0 or epoch == epochs - 1):
                print(f"Epoch {epoch}/{epochs}, Loss: {loss:.6f}")

    def predict(self, X: np.ndarray) -> np.ndarray:
        """
        Make predictions using the trained network.

        Args:
            X: Input data of shape (n_samples, n_features)

        Returns:
            Predictions of shape (n_samples, n_outputs)
        """
        activations, _ = self.forward(X)
        return activations[-1]

    def decide(self, state: np.ndarray) -> int:
        """
        Make a decision based on the current state (for agent applications).

        Args:
            state: Current state observation

        Returns:
            Action index (argmax of output)
        """
        if len(state.shape) == 1:
            state = state.reshape(1, -1)

        prediction = self.predict(state)
        return np.argmax(prediction, axis=1)[0]

    def save(self, filepath: str):
        """Save the agent's weights and configuration to a file."""
        model_data = {
            'layer_sizes': self.layer_sizes,
            'learning_rate': self.learning_rate,
            'activation': self.activation_name,
            'weights': [w.tolist() for w in self.weights],
            'biases': [b.tolist() for b in self.biases],
            'loss_history': self.loss_history
        }

        with open(filepath, 'w') as f:
            json.dump(model_data, f, indent=2)

        print(f"Agent saved to {filepath}")

    @classmethod
    def load(cls, filepath: str) -> 'NeuralNetworkAgent':
        """Load an agent from a saved file."""
        with open(filepath, 'r') as f:
            model_data = json.load(f)

        agent = cls(
            layer_sizes=model_data['layer_sizes'],
            learning_rate=model_data['learning_rate'],
            activation=model_data['activation']
        )

        agent.weights = [np.array(w) for w in model_data['weights']]
        agent.biases = [np.array(b) for b in model_data['biases']]
        agent.loss_history = model_data['loss_history']

        print(f"Agent loaded from {filepath}")
        return agent

    def evaluate(self, X: np.ndarray, y: np.ndarray) -> dict:
        """
        Evaluate the agent on test data.

        Args:
            X: Test data
            y: Test labels

        Returns:
            Dictionary with evaluation metrics
        """
        predictions = self.predict(X)

        # Mean Squared Error
        mse = np.mean((predictions - y) ** 2)

        # Accuracy (for classification - assumes one-hot encoding)
        if y.shape[1] > 1:
            pred_classes = np.argmax(predictions, axis=1)
            true_classes = np.argmax(y, axis=1)
            accuracy = np.mean(pred_classes == true_classes)
        else:
            accuracy = None

        metrics = {
            'mse': float(mse),
            'rmse': float(np.sqrt(mse)),
        }

        if accuracy is not None:
            metrics['accuracy'] = float(accuracy)

        return metrics


if __name__ == "__main__":
    # Example usage: XOR problem
    print("=" * 60)
    print("Neural Network Agent - XOR Problem Example")
    print("=" * 60)

    # XOR training data
    X_train = np.array([
        [0, 0],
        [0, 1],
        [1, 0],
        [1, 1]
    ])

    y_train = np.array([
        [0],
        [1],
        [1],
        [0]
    ])

    # Create and train agent
    print("\nCreating neural network agent with architecture: [2, 4, 1]")
    agent = NeuralNetworkAgent(
        layer_sizes=[2, 4, 1],
        learning_rate=0.5,
        activation='sigmoid'
    )

    print("\nTraining agent on XOR problem...")
    agent.train(X_train, y_train, epochs=2000, verbose=True)

    # Test predictions
    print("\n" + "=" * 60)
    print("Testing Agent Predictions:")
    print("=" * 60)
    predictions = agent.predict(X_train)

    for i, (input_data, target, pred) in enumerate(zip(X_train, y_train, predictions)):
        print(f"Input: {input_data} | Target: {target[0]} | Prediction: {pred[0]:.4f}")

    # Evaluate
    print("\n" + "=" * 60)
    metrics = agent.evaluate(X_train, y_train)
    print("Evaluation Metrics:")
    for key, value in metrics.items():
        print(f"  {key.upper()}: {value:.6f}")

    # Save agent
    print("\n" + "=" * 60)
    agent.save('xor_agent.json')

    # Load and test
    print("\nLoading saved agent...")
    loaded_agent = NeuralNetworkAgent.load('xor_agent.json')

    print("\nTesting loaded agent:")
    test_input = np.array([[1, 0]])
    result = loaded_agent.predict(test_input)
    print(f"Input: [1, 0] | Prediction: {result[0][0]:.4f}")

    print("\n" + "=" * 60)
    print("Example completed successfully!")
    print("=" * 60)
