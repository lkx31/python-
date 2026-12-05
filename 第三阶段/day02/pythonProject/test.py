def filter_even(nums):
    for i in nums:
        if i%2 ==0:
            list1.append(i)
    return list1
list1=[]
nums=[3,8,1,6,9,2]
result=filter_even(nums)
print(result)