"""
Classification Example using Neural Network Agent

This example demonstrates using the neural network agent for a classification task.
"""

import numpy as np
from neural_network_agent import NeuralNetworkAgent


def generate_spiral_data(n_points: int = 100, n_classes: int = 3, noise: float = 0.1):
    """Generate spiral dataset for classification."""
    X = np.zeros((n_points * n_classes, 2))
    y = np.zeros((n_points * n_classes, n_classes))

    for class_idx in range(n_classes):
        ix = range(n_points * class_idx, n_points * (class_idx + 1))
        r = np.linspace(0.0, 1, n_points)
        t = np.linspace(class_idx * 4, (class_idx + 1) * 4, n_points) + np.random.randn(n_points) * noise

        X[ix] = np.c_[r * np.sin(t), r * np.cos(t)]
        y[ix, class_idx] = 1

    return X, y


def main():
    print("=" * 70)
    print("Neural Network Agent - Multi-Class Classification Example")
    print("=" * 70)

    # Generate spiral dataset
    print("\nGenerating spiral dataset...")
    X_train, y_train = generate_spiral_data(n_points=100, n_classes=3, noise=0.1)
    X_test, y_test = generate_spiral_data(n_points=50, n_classes=3, noise=0.1)

    print(f"Training data shape: {X_train.shape}")
    print(f"Training labels shape: {y_train.shape}")
    print(f"Test data shape: {X_test.shape}")

    # Create agent with deeper architecture
    print("\nCreating neural network agent...")
    print("Architecture: [2, 16, 16, 3]")
    print("  - Input layer: 2 features (x, y coordinates)")
    print("  - Hidden layer 1: 16 neurons")
    print("  - Hidden layer 2: 16 neurons")
    print("  - Output layer: 3 neurons (3 classes)")

    agent = NeuralNetworkAgent(
        layer_sizes=[2, 16, 16, 3],
        learning_rate=0.1,
        activation='relu'
    )

    # Train the agent
    print("\n" + "=" * 70)
    print("Training the agent...")
    print("=" * 70)
    agent.train(X_train, y_train, epochs=1000, verbose=True, batch_size=32)

    # Evaluate on training data
    print("\n" + "=" * 70)
    print("Training Set Evaluation:")
    print("=" * 70)
    train_metrics = agent.evaluate(X_train, y_train)
    for key, value in train_metrics.items():
        print(f"  {key.upper()}: {value:.6f}")

    # Evaluate on test data
    print("\n" + "=" * 70)
    print("Test Set Evaluation:")
    print("=" * 70)
    test_metrics = agent.evaluate(X_test, y_test)
    for key, value in test_metrics.items():
        print(f"  {key.upper()}: {value:.6f}")

    # Test decision making
    print("\n" + "=" * 70)
    print("Agent Decision Making Examples:")
    print("=" * 70)

    test_states = [
        np.array([0.5, 0.5]),
        np.array([-0.5, 0.2]),
        np.array([0.0, -0.5]),
    ]

    for i, state in enumerate(test_states):
        decision = agent.decide(state)
        prediction = agent.predict(state.reshape(1, -1))[0]
        print(f"\nState {i + 1}: {state}")
        print(f"  Decision (Action): Class {decision}")
        print(f"  Confidence scores: {prediction}")

    # Save the trained agent
    print("\n" + "=" * 70)
    agent.save('classification_agent.json')

    print("\n" + "=" * 70)
    print("Classification example completed!")
    print("=" * 70)


if __name__ == "__main__":
    main()
