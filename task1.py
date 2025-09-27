def min_max_recursive(arr, low, high):
    """
    INTERNAL: Recursive helper function using indices (low, high) to find 
    MinMax using Divide and Conquer. This avoids copying sub-arrays.
    """
    
    # Base Case 1: Array has only one element (n=1)
    if low == high:
        return (arr[low], arr[low])

    # Base Case 2: Array has two elements (n=2)
    if low == high - 1:
        # One comparison to determine Min and Max
        if arr[low] < arr[high]:
            return (arr[low], arr[high])
        else:
            return (arr[high], arr[low])

    # Recursive Step: Array has more than two elements (n > 2)
    
    # 1. Divide: Find the middle point
    mid = (low + high) // 2
    
    # 2. Conquer: Recursively find MinMax in the left and right halves
    # Note: Right half starts at mid + 1
    min1, max1 = min_max_recursive(arr, low, mid)
    min2, max2 = min_max_recursive(arr, mid + 1, high)
    
    # 3. Combine: Merge the results
    
    # Final Min: min(min1, min2)
    final_min = min1 if min1 < min2 else min2

    # Final Max: max(max1, max2)
    final_max = max1 if max1 > max2 else max2
        
    return (final_min, final_max)


def find_min_max(arr):
    """
    The main public function. Finds the minimum and maximum elements in 
    an array using the Divide and Conquer method.

    Args:
        arr (list): Array of numbers of arbitrary length.

    Returns:
        tuple: (min_value, max_value)
    """
    n = len(arr)
    if n == 0:
        return (None, None) 
        
    # Launch the recursive process using the full array bounds
    return min_max_recursive(arr, 0, n - 1)


# Приклад використання
test_array = [3, 1, 4, 1, 5, 9, 2, 6]
min_val, max_val = find_min_max(test_array)
print(f"Масив: {test_array}")
print(f"Результат (min, max): ({min_val}, {max_val})") # (1, 9)
