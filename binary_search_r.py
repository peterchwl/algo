def binary_search_r(arr, target, l, r):
    if l > r:
        return -1
    
    mid = (l + r) // 2
    
    if arr[mid] > target:
        return binary_search_r(arr, target, l, mid-1)
    elif arr[mid] < target:
        return binary_search_r(arr, target, mid+1, r)
    
    return mid