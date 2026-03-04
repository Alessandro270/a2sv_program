n, m = map(int, input().split())
nums1 = [*map(int, input().split())]
nums2 = [*map(int, input().split())]
 
i, j = 0, 0
 
while i < m and j < n:
    while j < n and nums2[i] > nums1[j]:
        j += 1
    print(j, end=' ')
    i += 1
while i < m:
    print(j, end=' ')
    i += 1
