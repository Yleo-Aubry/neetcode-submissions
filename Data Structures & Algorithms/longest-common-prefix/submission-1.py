class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        s=""
        k=0
        while k<len(strs[0]):
            pre=strs[0][k]
            for word in strs:
                if k>=len(word) or word[k]!=pre:
                    return s
            k+=1
            s+=pre
        return s

            

