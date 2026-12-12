def min_k_bit_flips(nums, k):
    n = len(nums)
    flipped = [0] * n  # flipped[i] = 1 if a flip starts at i
    active = flips = 0
    for i in range(n):
        if i >= k:
            active ^= flipped[i - k]
        if nums[i] == active:  # current bit is 0 after applying active flips
            if i + k > n:
                return -1
            flipped[i] = 1
            active ^= 1
            flips += 1
    return flips


nums = list(map(int, input().split()))
k = int(input())
print(min_k_bit_flips(nums, k))
