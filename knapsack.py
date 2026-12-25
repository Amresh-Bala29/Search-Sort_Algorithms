#Knapsack problem, dynamic programming

#Dynamic Programming solution
def dp_knapsack():
  pass




#Recursive solution
# Time complexity - O(2^N)
def recur_knapsack(weights: list, values:list, capacity: int, i: int = 0) -> int:
  if capacity <= 0 or i >= len(values):
      return 0
  elif weights[i] > capacity:
      return recur_knapsack(weights, values, capacity, i + 1)
  else:
      include = values[i] + recur_knapsack(weights, values, capacity - weights[i], i + 1)
      exclude = recur_knapsack(weights, values, capacity, i + 1)
  return max(include, exclude)
    
