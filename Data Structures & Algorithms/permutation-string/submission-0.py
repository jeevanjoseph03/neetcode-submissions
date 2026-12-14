class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k=len(s1)
        n=len(s2)
        if k>n: return False

        s1count=Counter(s1)
        window=Counter(s2[:k])

        if window==s1count:return True

        for r in range(k,n):
            window[s2[r]]+=1
            leftchar=s2[r-k]
            window[leftchar]-=1

            if window[leftchar]==0:
                del window[leftchar]

            if window==s1count:return True
        return False    

