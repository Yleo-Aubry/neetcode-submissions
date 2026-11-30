class Solution:
    def countSeniors(self, details: List[str]) -> int:
        count =0
        for i in range(len(details)):
            if details[i][11] in ["7","8","9"] or (details[i][11]=="6" and details[i][12]!="0"):
                count+=1
        return count
