n, m = map(int, input().split())
nums1 = [*map(int, input().split())]
nums2 = [*map(int, input().split())]
l, r = 0, 0
while l < n and r < m:
    if nums1[l] < nums2[r]:
        print(nums1[l], end=' ')
        l += 1
    else:
        print(nums2[r], end=' ')
        r += 1
while l < n:
    print(nums1[l], end=' ')
    l += 1
while r < m:
    print(nums2[r], end=' ')
    r += 1
print()
