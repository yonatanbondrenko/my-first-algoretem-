def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    else:
        mid = len(arr) // 2
        left = merge_sort(arr[:mid])
        right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left:list, right:list) -> list:
     result = []
     left_index,right_index = 0,0
     while left_index< len(left) and right_index< len(right):
         if left[left_index] < right[right_index]:
             result.append(left[left_index])
             left_index += 1
         else:
             result.append(right[right_index])
             right_index += 1

     result += left[left_index:]
     result += right[right_index:]
     return result

if __name__ == '__main__':
    array = [3,8,7,5,2,1,-2,-9,0,-9,4]
    print(
        merge_sort(array)
    )
