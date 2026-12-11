class Solution(object):
    def canMakeSubsequence(self, s, t):
        m, n = len(s), len(t)
        if m > n:
            return False
        if m == 1:
            return True
        pref = [n] * m
        j = 0
        for i in range(m):
            while j < n and t[j] != s[i]:
                j += 1
            if j == n:
                break
            pref[i] = j
            j += 1
        if pref[m - 1] < n:
            return True
        suff = [-1] * m
        j = n - 1
        for i in range(m - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suff[i] = j
            j -= 1
        for i in range(m):
            left = pref[i - 1] if i > 0 else -1
            right = suff[i + 1] if i + 1 < m else n
            if left < n and right >= 0 and left + 1 < right:
                return True
        return False