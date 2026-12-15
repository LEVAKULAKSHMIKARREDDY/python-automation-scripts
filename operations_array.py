nums = [1,2,2,1,1,0]
w=0
for r in range(1,len(nums)):
    if nums[r]==nums[w]:
        nums[w]=nums[w]*2
        nums[r]=0
        w+=1
    else:
        w+=1
k=0
for l in range(len(nums)):
    if nums[l]!=0:
        nums[k]=nums[l]
        if k!=l:
            nums[l]=0
        k+=1
    print(nums)