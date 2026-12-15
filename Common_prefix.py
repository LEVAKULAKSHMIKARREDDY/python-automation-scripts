strs = ["flower","flow","flight"]
empty_dict={}
for i in strs[0]:
    empty_dict[i]=1
for j in range(1,len(strs)-1):
    for k in strs[j]:
        if k in empty_dict:
            empty_dict[k]+=1

print(empty_dict)