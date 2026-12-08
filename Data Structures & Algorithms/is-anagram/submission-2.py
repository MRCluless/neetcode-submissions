from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        a = defaultdict(int)
        b = defaultdict(int)

        for _ in s:
            a[_] += 1
        
        for _ in t:
            b[_] += 1

        return a == b