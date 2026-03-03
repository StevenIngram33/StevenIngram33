"""
Neural Network built from scratch using only the Python standard library.

No NumPy, no external dependencies — pure Python math.

Supports:
  - Arbitrary layer sizes (fully connected / dense)
  - Activation functions: ReLU, Sigmoid, Tanh, Linear
  - Loss functions: MSE, Huber
  - Xavier / He weight initialization
  - SGD with optional momentum
  - Gradient clipping for stability
  - Model save/load via JSON
"""

import math
import random
import json
from typing import List, Tuple, Optional, Callable

# Type aliases for clarity
Vector = List[float]
Matrix = List[Vector]


# ---------------------------------------------------------------------------
# Matrix / Vector math utilities (replacing NumPy)
# ---------------------------------------------------------------------------

def zeros(rows: int, cols: int) -> Matrix:
    return [[0.0] * cols for _ in range(rows)]


def zeros_vec(n: int) -> Vector:
    return [0.0] * n


def mat_shape(m: Matrix) -> Tuple[int, int]:
    return len(m), len(m[0]) if m else 0


def mat_mul(a: Matrix, b: Matrix) -> Matrix:
    """Matrix multiplication: a (m×k) @ b (k×n) → (m×n)."""
    m, k = len(a), len(a[0])
    n = len(b[0])
    result = zeros(m, n)
    for i in range(m):
        for j in range(n):
            s = 0.0
            for p in range(k):
                s += a[i][p] * b[p][j]
            result[i][j] = s
    return result


def mat_transpose(m: Matrix) -> Matrix:
    rows, cols = len(m), len(m[0])
    return [[m[r][c] for r in range(rows)] for c in range(cols)]


def mat_add(a: Matrix, b: Matrix) -> Matrix:
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def mat_sub(a: Matrix, b: Matrix) -> Matrix:
    return [[a[i][j] - b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def mat_scale(m: Matrix, s: float) -> Matrix:
    return [[m[i][j] * s for j in range(len(m[0]))] for i in range(len(m))]


def mat_elementwise_mul(a: Matrix, b: Matrix) -> Matrix:
    return [[a[i][j] * b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def mat_copy(m: Matrix) -> Matrix:
    return [row[:] for row in m]


def mat_sum_rows(m: Matrix) -> Matrix:
    """Sum across rows → (1, cols)."""
    cols = len(m[0])
    result = [0.0] * cols
    for row in m:
        for j in range(cols):
            result[j] += row[j]
    return [result]


def mat_norm(m: Matrix) -> float:
    s = 0.0
    for row in m:
        for v in row:
            s += v * v
    return math.sqrt(s)


def add_bias_row(m: Matrix, bias: Matrix) -> Matrix:
    """Add bias (1×cols) to every row of m (batch×cols)."""
    b = bias[0]
    return [[m[i][j] + b[j] for j in range(len(b))] for i in range(len(m))]


def vec_argmax(v: Vector) -> int:
    best_i = 0
    best_v = v[0]
    for i in range(1, len(v)):
        if v[i] > best_v:
            best_v = v[i]
            best_i = i
    return best_i


def vec_max(v: Vector) -> float:
    return max(v)


def mean_of_matrix(m: Matrix) -> float:
    total = 0.0
    count = 0
    for row in m:
        for v in row:
            total += v
            count += 1
    return total / max(count, 1)


# ---------------------------------------------------------------------------
# Activation helpers (element-wise on matrices)
# ---------------------------------------------------------------------------

def _apply(m: Matrix, fn: Callable[[float], float]) -> Matrix:
    return [[fn(v) for v in row] for row in m]


def relu(m: Matrix) -> Matrix:
    return _apply(m, lambda v: max(0.0, v))


def relu_deriv(m: Matrix) -> Matrix:
    return _apply(m, lambda v: 1.0 if v > 0 else 0.0)


def sigmoid(m: Matrix) -> Matrix:
    def _sig(v: float) -> float:
        v = max(-500.0, min(500.0, v))
        return 1.0 / (1.0 + math.exp(-v))
    return _apply(m, _sig)


def sigmoid_deriv(m: Matrix) -> Matrix:
    def _sd(v: float) -> float:
        s = 1.0 / (1.0 + math.exp(-max(-500.0, min(500.0, v))))
        return s * (1.0 - s)
    return _apply(m, _sd)


def tanh_act(m: Matrix) -> Matrix:
    return _apply(m, math.tanh)


def tanh_deriv(m: Matrix) -> Matrix:
    return _apply(m, lambda v: 1.0 - math.tanh(v) ** 2)


def linear_act(m: Matrix) -> Matrix:
    return mat_copy(m)


def linear_deriv(m: Matrix) -> Matrix:
    return [[1.0] * len(row) for row in m]


ACTIVATIONS = {
    "relu": (relu, relu_deriv),
    "sigmoid": (sigmoid, sigmoid_deriv),
    "tanh": (tanh_act, tanh_deriv),
    "linear": (linear_act, linear_deriv),
}


# ---------------------------------------------------------------------------
# Loss helpers
# ---------------------------------------------------------------------------

def mse_loss(predicted: Matrix, target: Matrix) -> float:
    total = 0.0
    count = 0
    for i in range(len(predicted)):
        for j in range(len(predicted[0])):
            total += (predicted[i][j] - target[i][j]) ** 2
            count += 1
    return total / max(count, 1)


def mse_loss_deriv(predicted: Matrix, target: Matrix) -> Matrix:
    n = len(predicted)
    return [
        [2.0 * (predicted[i][j] - target[i][j]) / n for j in range(len(predicted[0]))]
        for i in range(n)
    ]


def huber_loss(predicted: Matrix, target: Matrix, delta: float = 1.0) -> float:
    total = 0.0
    count = 0
    for i in range(len(predicted)):
        for j in range(len(predicted[0])):
            diff = abs(predicted[i][j] - target[i][j])
            if diff <= delta:
                total += 0.5 * diff ** 2
            else:
                total += delta * (diff - 0.5 * delta)
            count += 1
    return total / max(count, 1)


def huber_loss_deriv(predicted: Matrix, target: Matrix, delta: float = 1.0) -> Matrix:
    n = len(predicted)
    result = zeros(n, len(predicted[0]))
    for i in range(n):
        for j in range(len(predicted[0])):
            diff = predicted[i][j] - target[i][j]
            if abs(diff) <= delta:
                result[i][j] = diff / n
            else:
                result[i][j] = delta * (1.0 if diff > 0 else -1.0) / n
    return result


LOSSES = {
    "mse": (mse_loss, mse_loss_deriv),
    "huber": (huber_loss, huber_loss_deriv),
}


# ---------------------------------------------------------------------------
# Neural Network
# ---------------------------------------------------------------------------

class NeuralNetwork:
    """Multi-layer perceptron with configurable architecture — pure Python."""

    def __init__(
        self,
        layer_sizes: List[int],
        activations: Optional[List[str]] = None,
        loss: str = "mse",
        learning_rate: float = 1e-3,
        momentum: float = 0.0,
        grad_clip: float = 5.0,
        seed: Optional[int] = None,
    ):
        if seed is not None:
            random.seed(seed)

        self.layer_sizes = layer_sizes
        self.num_layers = len(layer_sizes) - 1
        self.learning_rate = learning_rate
        self.momentum = momentum
        self.grad_clip = grad_clip

        # Activations
        if activations is None:
            activations = ["relu"] * (self.num_layers - 1) + ["linear"]
        assert len(activations) == self.num_layers
        self.activation_names = activations
        self.act_fns = [ACTIVATIONS[a][0] for a in activations]
        self.act_derivs = [ACTIVATIONS[a][1] for a in activations]

        # Loss
        assert loss in LOSSES
        self.loss_fn, self.loss_deriv = LOSSES[loss]

        # Initialize weights & biases
        self.weights: List[Matrix] = []
        self.biases: List[Matrix] = []
        for i in range(self.num_layers):
            fan_in = layer_sizes[i]
            fan_out = layer_sizes[i + 1]
            if activations[i] == "relu":
                std = math.sqrt(2.0 / fan_in)
            else:
                std = math.sqrt(2.0 / (fan_in + fan_out))
            w = [[random.gauss(0, std) for _ in range(fan_out)] for _ in range(fan_in)]
            b = [[0.0] * fan_out]
            self.weights.append(w)
            self.biases.append(b)

        # Velocity buffers for momentum
        self.vel_w = [zeros(len(w), len(w[0])) for w in self.weights]
        self.vel_b = [zeros(1, len(b[0])) for b in self.biases]

        # Cache
        self._z_cache: List[Matrix] = []
        self._a_cache: List[Matrix] = []

    # ------------------------------------------------------------------
    # Forward
    # ------------------------------------------------------------------

    def forward(self, x: Matrix) -> Matrix:
        """
        Forward pass.

        Parameters
        ----------
        x : Matrix, shape (batch, input_dim)

        Returns
        -------
        Matrix, shape (batch, output_dim)
        """
        self._a_cache = [mat_copy(x)]
        self._z_cache = []
        a = x
        for i in range(self.num_layers):
            z = add_bias_row(mat_mul(a, self.weights[i]), self.biases[i])
            self._z_cache.append(z)
            a = self.act_fns[i](z)
            self._a_cache.append(mat_copy(a))
        return a

    def predict(self, x: Matrix) -> Matrix:
        """Alias for forward."""
        return self.forward(x)

    # ------------------------------------------------------------------
    # Backward
    # ------------------------------------------------------------------

    def backward(self, predicted: Matrix, target: Matrix) -> float:
        """Backward pass + parameter update. Returns scalar loss."""
        loss_val = self.loss_fn(predicted, target)
        grad = self.loss_deriv(predicted, target)

        for i in reversed(range(self.num_layers)):
            # Gradient through activation
            act_d = self.act_derivs[i](self._z_cache[i])
            grad = mat_elementwise_mul(grad, act_d)

            # Gradients for weights and biases
            dw = mat_mul(mat_transpose(self._a_cache[i]), grad)
            db = mat_sum_rows(grad)

            # Gradient clipping
            dw_norm = mat_norm(dw)
            if dw_norm > self.grad_clip:
                dw = mat_scale(dw, self.grad_clip / dw_norm)
            db_norm = mat_norm(db)
            if db_norm > self.grad_clip:
                db = mat_scale(db, self.grad_clip / db_norm)

            # Propagate gradient to previous layer
            grad = mat_mul(grad, mat_transpose(self.weights[i]))

            # SGD with momentum
            rows_w, cols_w = len(self.weights[i]), len(self.weights[i][0])
            for r in range(rows_w):
                for c in range(cols_w):
                    self.vel_w[i][r][c] = (
                        self.momentum * self.vel_w[i][r][c]
                        - self.learning_rate * dw[r][c]
                    )
                    self.weights[i][r][c] += self.vel_w[i][r][c]

            cols_b = len(self.biases[i][0])
            for c in range(cols_b):
                self.vel_b[i][0][c] = (
                    self.momentum * self.vel_b[i][0][c]
                    - self.learning_rate * db[0][c]
                )
                self.biases[i][0][c] += self.vel_b[i][0][c]

        return loss_val

    # ------------------------------------------------------------------
    # Train step
    # ------------------------------------------------------------------

    def train_step(self, x: Matrix, y: Matrix) -> float:
        """Single forward + backward pass. Returns loss."""
        pred = self.forward(x)
        return self.backward(pred, y)

    # ------------------------------------------------------------------
    # Serialization (JSON)
    # ------------------------------------------------------------------

    def get_parameters(self) -> List[Tuple[Matrix, Matrix]]:
        return [(mat_copy(w), mat_copy(b)) for w, b in zip(self.weights, self.biases)]

    def set_parameters(self, params: List[Tuple[Matrix, Matrix]]) -> None:
        for i, (w, b) in enumerate(params):
            self.weights[i] = mat_copy(w)
            self.biases[i] = mat_copy(b)

    def save(self, path: str) -> None:
        """Save network parameters to a JSON file."""
        data = {
            "layer_sizes": self.layer_sizes,
            "activations": self.activation_names,
            "weights": self.weights,
            "biases": self.biases,
        }
        with open(path, "w") as f:
            json.dump(data, f)

    def load(self, path: str) -> None:
        """Load network parameters from a JSON file."""
        with open(path, "r") as f:
            data = json.load(f)
        self.weights = data["weights"]
        self.biases = data["biases"]

    # ------------------------------------------------------------------
    # Utilities
    # ------------------------------------------------------------------

    def summary(self) -> str:
        lines = ["Neural Network Summary", "=" * 50]
        total_params = 0
        for i in range(self.num_layers):
            w_params = len(self.weights[i]) * len(self.weights[i][0])
            b_params = len(self.biases[i][0])
            layer_params = w_params + b_params
            total_params += layer_params
            lines.append(
                f"Layer {i}: {self.layer_sizes[i]} -> {self.layer_sizes[i+1]}  "
                f"| activation={self.activation_names[i]}  "
                f"| params={layer_params:,}"
            )
        lines.append("=" * 50)
        lines.append(f"Total parameters: {total_params:,}")
        return "\n".join(lines)

    def __repr__(self) -> str:
        return (
            f"NeuralNetwork(layers={self.layer_sizes}, "
            f"activations={self.activation_names}, "
            f"lr={self.learning_rate})"
        )
