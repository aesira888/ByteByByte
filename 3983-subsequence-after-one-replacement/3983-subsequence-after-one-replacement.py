class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        pref = [m + 1] * (n + 1)
        pref[0] = 0
        j = 0
        for k in range(n):
            while j < m and t[j] != s[k]:
                j += 1
            if j == m:
                break
            j += 1
            pref[k + 1] = j

        suff = [-1] * (n + 1)
        suff[n] = m
        j = m - 1
        for k in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[k]:
                j -= 1
            if j < 0:
                break
            suff[k] = j
            j -= 1

        return any(pref[k] < suff[k + 1] for k in range(n))