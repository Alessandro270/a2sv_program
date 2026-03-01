class Solution: 
    def selectionSort(self, arr):
        n = len(arr)
        for i in range(n):
            k = i
            for j in range(i+1, n):
                if arr[k] > arr[j]:
                    k = j
            arr[k], arr[i] = arr[i], arr[k]
        return arr