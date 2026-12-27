"""
Binary Search
url: http://rosalind.info/problems/bins/

Given: Two positive integers n≤105 and m≤105, a sorted array A[1..n] of integers from −105 to 105 and a list of m integers −105≤k1,k2,…,km≤105.
Return: For each ki, output an index 1≤j≤n s.t. A[j]=ki or "-1" if there is no such index.
"""

def bins(x, arr):
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if x == arr[mid]:
            return mid + 1
        if x < arr[mid]:
            high = mid - 1
        else:
            low = mid + 1
    return -1

if __name__ == "__main__":
    with open("../data/rosalind_bins.txt", "r") as f:
        n = int(f.readline().strip())
        m = int(f.readline().strip())
        arr = [int(i) for i in f.readline().strip().split(" ")]
        list_m = [int(i) for i in f.readline().strip().split(" ")]
    print(*[bins(x, arr) for x in list_m])