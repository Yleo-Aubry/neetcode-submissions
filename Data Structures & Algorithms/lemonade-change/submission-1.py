from typing import List


class Solution:

  def lemonadeChange(self, bills: List[int]) -> bool:
    pocket = {5: 0, 10: 0, 20: 0}
    for bill in bills:
      more = bill - 5
      while more > 0:
        if more >= 15:
          if pocket[10] >= 1:
            if pocket[5] >= 1:
              pocket[10] -= 1
              pocket[5] -= 1
              more -= 15
            elif pocket[5] >= 3:
              pocket[5] -= 3
              more -= 15
            else:
              return False
          elif pocket[5] >= 3:
            pocket[5] -= 3
            more -= 15
          else:
            return False
        elif more >= 10:
          if pocket[10] == 0:
            if pocket[5] >= 2:
              pocket[5] -= 2
              more -= 10
            else:
              return False
          else:
            pocket[10] -= 1
            more -= 10
        else:
          if pocket[5] == 0:
            return False
          else:
            pocket[5] -= 1
            more -= 5
      pocket[bill] += 1
    return True
