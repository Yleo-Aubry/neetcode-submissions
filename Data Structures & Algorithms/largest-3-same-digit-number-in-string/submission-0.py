class Solution:
    def largestGoodInteger(self, num: str) -> str:
        L=[]
        for i in range (len(num)-2):
            if num[i]==num[i+1]==num[i+2]:
                L.append(num[i:i+3])
        if not L :
            return ""
        else :
            res="000"
            for num in L :
                if int(num)>int(res):
                    res=num
            return res

