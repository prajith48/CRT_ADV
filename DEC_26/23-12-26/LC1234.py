def balancedString(self, s):
    n = len(s)
    target = n // 4
    t = {}
    for c in s:
        t[c] = t.get(c, 0) + 1
    if all(t.get(c, 0) == target for c in "QWER"):
        return 0
    i = 0
    ans = n
    for j in range(n):
        t[s[j]] -= 1
        while all(t.get(c, 0) <= target for c in "QWER"):
            ans = min(ans, j - i + 1)

            t[s[i]] += 1
            i += 1
    return ans