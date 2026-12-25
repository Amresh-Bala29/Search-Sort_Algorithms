#Linear search 

"""
#Time complexity: O(N)
Space complexity: 0(1)
Cons: 
    1. Time complexity scales poorly (VERY BIG DOWNSIDE)
Pros: 
    1. Search space does NOT need to be sorted
    2. Good for data structures wo/ random accessing
    3. Most efficient space complexity -> O(1)
    4. easy to implement
"""

def linearSearch(lst: list, target: int) -> str:
  for index in range(len(lst)):
    if lst[index] == target:
      return f"Target found at index: {index}"
  return "Target not found"
