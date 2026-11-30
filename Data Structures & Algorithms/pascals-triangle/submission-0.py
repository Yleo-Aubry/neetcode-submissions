class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        L=[]
        for k in range (numRows):
            l=k+1
            if l<=2:
                row=[1]*l
            else : 
                row=[]
                for i in range(l):
                    if i==0 or i==l-1:
                        row.append(1)
                    else :
                        row.append(L[k-1][i-1]+L[k-1][i])
            L.append(row)
        return L
                
