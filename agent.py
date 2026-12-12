from typing import Union


class Agent:
  def __init__(self):
    self.num_cols = 7
    self.num_rows = 6
    self.reset()

  def calculate_move(self, col: Union[int, None]) -> int:
    center = self.num_cols // 2

    # Opening move: claim the center column if available
    if col is None and self.col_heights[center] < self.num_rows:
      self.col_heights[center] += 1
      return center

    # Record the opponent's move if it is within bounds and not full
    if col is not None:
      opp_col = int(col)
      if 0 <= opp_col < self.num_cols and self.col_heights[opp_col] < self.num_rows:
        self.col_heights[opp_col] += 1

    valid = self._valid_moves()
    if not valid:
      return 0  # Board is full; return a default column

    # Pick the valid column closest to the center (if there's a tie then go by lower index)
    move = min(valid, key=lambda c: (abs(c - center), c))
    self.col_heights[move] += 1
    return move
  
  # Reset the column heights to zero for a new game
  def reset(self):
    self.col_heights = [0] * self.num_cols

  # Return a list of valid columns that are not full
  def _valid_moves(self) -> list[int]:
    return [c for c in range(self.num_cols) if self.col_heights[c] < self.num_rows]
