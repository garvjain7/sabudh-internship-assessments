def decrypt(code, k):
    n = len(code)
    if k == 0:
        return [0] * n
    # sliding window over the circular array
    start, end = (1, k) if k > 0 else (n + k, n - 1)
    window = sum(code[i % n] for i in range(start, end + 1))
    res = []
    for i in range(n):
        res.append(window)
        window -= code[start % n]
        start += 1
        end += 1
        window += code[end % n]
    return res


code = list(map(int, input().split()))
k = int(input())
print(decrypt(code, k))
