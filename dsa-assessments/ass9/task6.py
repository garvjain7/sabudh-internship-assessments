def generate(chars, k, prefix=""):
    if k == 0:
        print(prefix)
        return
    for c in chars:
        generate(chars, k - 1, prefix + c)


chars = input().split()
k = int(input())
generate(chars, k)