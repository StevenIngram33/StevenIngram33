"""
Grid World Environment for the neural network agent.

Zero external dependencies — pure Python standard library.

The agent starts at the top-left corner and must navigate to the
bottom-right goal while avoiding obstacles.

Grid legend:
  . = empty   A = agent   X = obstacle   G = goal
"""

import random as _random
from collections import deque
from typing import Tuple, Optional, List, Dict, Set

Vector = List[float]


class GridWorld:
    """
    A configurable grid world with obstacles.

    State: one-hot encoded position → vector of size rows*cols.
    Actions: 0=UP, 1=DOWN, 2=LEFT, 3=RIGHT
    """

    ACTIONS: Dict[int, str] = {0: "UP", 1: "DOWN", 2: "LEFT", 3: "RIGHT"}
    ACTION_DELTAS: Dict[int, Tuple[int, int]] = {
        0: (-1, 0),
        1: (1, 0),
        2: (0, -1),
        3: (0, 1),
    }

    def __init__(
        self,
        rows: int = 6,
        cols: int = 6,
        obstacle_ratio: float = 0.2,
        max_steps: int = 100,
        seed: Optional[int] = None,
    ):
        self.rows = rows
        self.cols = cols
        self.max_steps = max_steps
        self.rng = _random.Random(seed)

        self.start: Tuple[int, int] = (0, 0)
        self.goal: Tuple[int, int] = (rows - 1, cols - 1)

        # Place obstacles randomly (avoid start and goal)
        free_cells = [
            (r, c)
            for r in range(rows)
            for c in range(cols)
            if (r, c) != self.start and (r, c) != self.goal
        ]
        self.rng.shuffle(free_cells)
        num_obstacles = int(rows * cols * obstacle_ratio)
        self.obstacles: Set[Tuple[int, int]] = set(free_cells[:num_obstacles])

        # Ensure a path exists; clear obstacles if blocked
        if not self._path_exists():
            self.obstacles.clear()

        # Agent state
        self.agent_pos: Tuple[int, int] = self.start
        self.steps: int = 0
        self.done: bool = False

    # ------------------------------------------------------------------
    # Properties
    # ------------------------------------------------------------------

    @property
    def state_dim(self) -> int:
        return 11  # feature-based encoding

    @property
    def action_dim(self) -> int:
        return 4

    # ------------------------------------------------------------------
    # Gym-like interface
    # ------------------------------------------------------------------

    def reset(self) -> Vector:
        self.agent_pos = self.start
        self.steps = 0
        self.done = False
        return self._get_state()

    def step(self, action: int) -> Tuple[Vector, float, bool, dict]:
        assert 0 <= action < 4, f"Invalid action: {action}"

        if self.done:
            return self._get_state(), 0.0, True, {"reason": "already_done"}

        self.steps += 1
        dr, dc = self.ACTION_DELTAS[action]
        new_r = self.agent_pos[0] + dr
        new_c = self.agent_pos[1] + dc

        if (
            0 <= new_r < self.rows
            and 0 <= new_c < self.cols
            and (new_r, new_c) not in self.obstacles
        ):
            self.agent_pos = (new_r, new_c)

        if self.agent_pos == self.goal:
            reward = 10.0
            self.done = True
            info = {"reason": "goal_reached"}
        elif self.steps >= self.max_steps:
            reward = -1.0
            self.done = True
            info = {"reason": "max_steps"}
        else:
            reward = -0.1
            info = {}

        return self._get_state(), reward, self.done, info

    # ------------------------------------------------------------------
    # State encoding
    # ------------------------------------------------------------------

    def _get_state(self) -> Vector:
        """
        Feature-based state encoding (more informative than one-hot):
          [0] agent_row (normalized)
          [1] agent_col (normalized)
          [2] goal_row (normalized)
          [3] goal_col (normalized)
          [4] delta_row to goal (signed, normalized)
          [5] delta_col to goal (signed, normalized)
          [6] manhattan distance (normalized)
          [7..10] wall/obstacle in each direction (1=blocked, 0=free)
        """
        r, c = self.agent_pos
        gr, gc = self.goal
        max_dim = max(self.rows, self.cols) - 1
        if max_dim == 0:
            max_dim = 1

        state = [
            r / max_dim,
            c / max_dim,
            gr / max_dim,
            gc / max_dim,
            (gr - r) / max_dim,
            (gc - c) / max_dim,
            (abs(gr - r) + abs(gc - c)) / (2 * max_dim),
        ]

        # Check blocked directions: UP, DOWN, LEFT, RIGHT
        for action in range(4):
            dr, dc = self.ACTION_DELTAS[action]
            nr, nc = r + dr, c + dc
            blocked = (
                nr < 0 or nr >= self.rows or
                nc < 0 or nc >= self.cols or
                (nr, nc) in self.obstacles
            )
            state.append(1.0 if blocked else 0.0)

        return state

    # ------------------------------------------------------------------
    # Rendering
    # ------------------------------------------------------------------

    def render(self) -> str:
        lines = [f"Step: {self.steps}/{self.max_steps}  Done: {self.done}"]
        lines.append("+" + "---+" * self.cols)
        for r in range(self.rows):
            row_str = "|"
            for c in range(self.cols):
                if (r, c) == self.agent_pos:
                    cell = " A "
                elif (r, c) == self.goal:
                    cell = " G "
                elif (r, c) in self.obstacles:
                    cell = " X "
                else:
                    cell = " . "
                row_str += cell + "|"
            lines.append(row_str)
            lines.append("+" + "---+" * self.cols)
        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Utilities
    # ------------------------------------------------------------------

    def _path_exists(self) -> bool:
        visited: Set[Tuple[int, int]] = set()
        queue: deque = deque([self.start])
        visited.add(self.start)
        while queue:
            r, c = queue.popleft()
            if (r, c) == self.goal:
                return True
            for dr, dc in self.ACTION_DELTAS.values():
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < self.rows
                    and 0 <= nc < self.cols
                    and (nr, nc) not in visited
                    and (nr, nc) not in self.obstacles
                ):
                    visited.add((nr, nc))
                    queue.append((nr, nc))
        return False

    def __repr__(self) -> str:
        return (
            f"GridWorld({self.rows}x{self.cols}, "
            f"obstacles={len(self.obstacles)}, "
            f"agent={self.agent_pos}, goal={self.goal})"
        )
