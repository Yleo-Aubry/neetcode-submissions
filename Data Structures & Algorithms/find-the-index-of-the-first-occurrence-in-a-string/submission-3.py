class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        for i in range(len(haystack)-len(needle)+1):
            if haystack[i]==needle[0]:
                j=1
                bo=True
                while j<len(needle):
                    if haystack[i+j]!=needle[j]:
                        bo=False
                    j+=1
                if bo :
                    return i
        return -1