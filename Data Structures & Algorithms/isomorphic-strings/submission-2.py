class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        used=set()
        mapping={}
        for char_s,char_t in zip(s,t):
            
                if char_s in mapping :
                    if mapping[char_s]!=char_t:
                        return False
                else :
                    if char_t in used:
                        return False
                    used.add(char_t)
                    mapping[char_s]=char_t
        return True