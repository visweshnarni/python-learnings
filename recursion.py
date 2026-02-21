def rev(arr,l,r):
    if l>=r:
        return
    arr[l],arr[r]=arr[r],arr[l]
    rev(arr,l+1,r-1)
arr=[1,2,3,4,5]
rev(arr,0,len(arr)-1)
print(arr)