from collections import Counter
class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        occ=Counter(students)
        for s in sandwiches:
            if occ[s]>=1:
                occ[s]-=1
            else : 
                return occ[0]+occ[1]
        return 0 