class Solution:
    def calPoints(self, operations: List[str]) -> int:
        L=[]
        for o in operations :
            if o=="+":
                L.append(L[-1]+L[-2])
            elif o=="C":
                L.pop()
            elif o=="D":
                L.append(L[-1]*2)
            else :
                L.append(int(o))
        return sum(L)