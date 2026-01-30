class Solution:
    def isSubset(self, a, b):
        a.sort()
        b.sort()
        j = 0
        for i, num in enumerate(a):
            if j >= len(b):
                break
            if num == b[j]:
                j += 1
        return j == len(b)
