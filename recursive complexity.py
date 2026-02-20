def prints(n):
    if(n<=0):
        return
    print("Codingal")
    prints(n/2)
    prints(n/2)
prints(5)
#recurrence expression: Tn = 2(Tn/2) + 1
#sequence of recurrence tree method = n , n/2 , n/4 , n/8 , n/16 , n/32 ......
#time complexity = O(nlogn)