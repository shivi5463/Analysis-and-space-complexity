def sum(n):
    return n*(n+1)/2
print(sum(5))
#time complexity = O(1)
#space complexity  = input space + auxiliary space = 1 + 0 = O(1)

def arraysum(a):
    sum=0
    for i in a:
        sum = sum + i

    return(sum)

a = [12, 3, 4, 15]
print(arraysum(a))
#time complexity = O(n)
#space complexity = O(n) + O(1) = O(n)
#n = size of array