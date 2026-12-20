def decrypt(self, code, k):
    n = len(code)
    result = [0] * n
    if k == 0:
        return result
    if k > 0:
        window_sum = sum(code[i % n] for i in range(1, k + 1))
        for i in range(n):
            result[i] = window_sum
            outgoing = code[(i + 1) % n]
            incoming = code[(i + k + 1) % n]
            window_sum = window_sum - outgoing + incoming
    else:
        k = abs(k)
        window_sum = sum(code[-i % n] for i in range(1, k + 1))
        for i in range(n):
            result[i] = window_sum
            outgoing = code[(i - k) % n]
            incoming = code[i]
            window_sum = window_sum - outgoing + incoming
    return result
