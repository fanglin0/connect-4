from typing import Union
import random 

class Agent:
  def __init__(self):
    self.num_cols = 7
    self.num_rows = 6
    self.reset()

  def calculate_move(self, col: Union[int, None]) -> int:
    if col is None:
      opp_col = int(col)
      # TODO: Determine what move to make when going first
      # Always take the middle if going first
      # return 4;
      #raise NotImplementedError("Agent needs to implement calculate_move")
      if 0 <= opp_col<self.num_cols and self.col_heights[opp_col] < self.num_rows:
        self.col_heights[opp_col] +=1

      valid = self._valid_moves()
      if not valid:
        return 0     

      center = self.num_cols //2
      move = min(valid, key=lambda c: (abs(c-center), c))

      self.col_heights[move]+=1
      return move 
      # randomize first move but itd always b col random, row 0
    # TODO: Determine what move to make, given the opponent just played in the 'col' index of the board
    # raise NotImplementedError("Agent needs to implement calculate_move")

  def reset(self):
    # TODO: Reset the Agent's internal states for a new game
    # raise NotImplementedError("Agent needs to implement reset()")
    self.col_heights = [0] *self.num_cols
    # while True:
    #   calculate_move()
  
  def _valid_moves(self) -> list[int]:
    return [c for c in range(self.num_cols) if self.col_heights[c]<self.num_rows]
