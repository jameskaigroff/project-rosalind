"""
Insertion Sort
url: http://rosalind.info/problems/ins/

Given: A positive integer n≤103 and an array A[1..n] of integers.
Return: The number of swaps performed by insertion sort algorithm on A[1..n].
"""

def ins(array):
    swap = 0
    for i in range(len(array)):
        k = i
        while k > 0 and array[k] < array[k-1]:
            array[k-1], array[k] = array[k], array[k-1]
            swap += 1
            k -= 1
    # return array
    return swap

if __name__ == "__main__":
    with open('../data/rosalind_ins.txt', 'r') as f:
        f.readline()
        s = [int(i) for i in f. readline().strip().split(' ')]
        print(ins(s))