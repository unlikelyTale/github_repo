## Prime numbers

# inp = int(input("Enter a number :"))
# i = 2
# while i < inp:
#     if inp%i == 0:
#         print("Its not a prime number")
#         break
#     else:
#         i = i+1
#         continue
# else: # This `else` belongs to the `while` loop, executed if no `break` occurs
#     print("Its a prime number")


## Diff of sum and product of 2 no.s - Check how to find last digit of a number

# inp = int(input("Enter an input number :"))
# product = 1
# sum = 0
# while (inp > 0):
#     digit = inp % 10
#     product = product * digit
#     sum = sum + digit
#     inp = inp // 10
# print(f"Product is {product} and sum is {sum} and diff is {product - sum}")


## Check if a number is power of 2 - Find if there is one count bit 
# in the number's binary representation

# inp = int(input("Enter an input number :"))
# bin_int = bin(inp)[2:]
# cnt = 0
# for i in bin_int:
#     if i == '1':
#         cnt = cnt+1
# print('Power of 2') if cnt == 1 else print('Not power of 2')


## Find complement base 10 - (Bitmasking)-Mask is a type of variable we create to 
# consider certain bits and reject certain bits.mask uses & with ~(input) to do so

# inp = int(input("Enter an input number :"))
# print(inp.bit_length())
# print(inp.bit_count())
# neg_inp = ~(inp)
# mask = 0
# while (inp!=0):
#     inp = inp >> 1
#     mask = mask << 1
#     mask = mask | 1
# ans = neg_inp & mask
# print(ans)
# print(1<<3)


## Reverse a list - Can also use two pointers pointing to start and end of list 
# then keep swapping them and move 
# start pointer to right and end pointer to left

# lst = [1,2,3,4]
# string = 'abcd' 
# print(lst[::-1])
# print(string[::-1])  ## Pythonic way


## XOR method to find unique element

# lst = [4, 1, 2, 1, 2]
# result = 0
# for num in lst:
#     result ^= num  # XOR all numbers
# print(result)  # Output: 4 (the unique number)

## Two Pointers and Sliding Window

# 1. Find max sum from k cont. elements, elements selected only from strtt or end

# lst = [6,2,3,4,7,2,1,7,1]
# k = 4
# lsum = 0
# rsum = 0
# maxsum = 0
# i = 0
# while i < k:
#     lsum = lsum + lst[i]
#     i += 1
# maxsum = max(lsum,maxsum)
# rindex = len(lst) - 1
# i -= 1
# while i >= 0:
#     lsum = lsum - lst[i]
#     rsum = rsum + lst[rindex]
#     maxsum = max(maxsum,lsum+rsum)
#     rindex -= 1
#     i -= 1
# print(maxsum)

# 2. Longest Substring without repeating characters

# s = "cadbzabcd"
# l = 0
# r = 0
# maxlen = 0
# length = 0
# lst = [-1]*256
# while r < len(s):
#     if lst[ord(s[r])] == -1 or lst[ord(s[r])] < l:
#         length = r-l+1
#         lst[ord(s[r])] = r
#         r += 1
#     elif lst[ord(s[r])] != -1 and lst[ord(s[r])] > l:
#         maxlen = max(length,maxlen)
#         l = lst[ord(s[r])] + 1
#         lst[ord(s[r])] = r
#         r += 1

# print(max(length,maxlen))

#3.Max Consecutive Ones III

# nums = [1,1,1,1,0,0,0,1,1,1]
# k = 2
# max_w = 0
# num_zeros = 0
# n = len(nums)
# l = 0

# for r in range(n):
#     if nums[r] == 0:
#         num_zeros += 1

#     while num_zeros > k:
#         if nums[l] == 0:
#             num_zeros -= 1
#         l += 1
#     if num_zeros <= k:
#         w = r - l + 1
#         max_w = max(max_w, w)

# print(max_w)

# # Time Complexity: O(n)
# # Space Complexity: O(1)


#4Fruit into baskets

# from collections import defaultdict
# nums = [3,3,3,1,2,1,1,2,3,3,4]
# basket = 2
# cnt_dict = defaultdict(int)
# l,r =0,0
# max_length = 0
# for r in range(len(nums)):
#     cnt_dict[nums[r]] += 1
#     while len(cnt_dict) > basket:
#         cnt_dict[nums[l]] -= 1
#         if cnt_dict[nums[l]] == 0:
#             del cnt_dict[nums[l]] 
#         l = l + 1
#     if len(cnt_dict) <= basket:
#         max_length = max(max_length,(r-l+1))
# print(max_length)

# 5.No. of Substrings conytaining all 3 characters
# Approach 1
from collections import defaultdict
# s = 'bbacba'
# l = 0
# r = 0
# cnt = 0
# map_dict = defaultdict(int)
# for r in range(len(s)):
#     map_dict[s[r]] = r
#     while len(map_dict) == 3:
#         cnt = cnt + (len(s) - map_dict[max(map_dict,key=lambda k: map_dict[k])])
#         if l in map_dict.values():
#             del map_dict[s[l]]
#         l = l + 1 
# print(cnt)



## Unique no. of Occurances
#1.
# lst = [7,7,3,3,8,8,8]
# cnt = {}
# for item in lst:
#     cnt[item] = cnt.get(item,0) + 1
# print(cnt)
# ans = []
# for value in cnt.values():
#     ans.append(value)
# print(ans)
# print(True) if len(ans) == len(set(ans)) else print(False)

#2.
# from collections import Counter
# # Input list
# lst = [7, 7, 3, 3, 8, 8, 8]
# # Count occurrences using Counter
# cnt = Counter(lst)
# # Check if occurrences are unique
# print(True) if len(cnt.values()) == len(set(cnt.values())) else print(False)


## Finding duplicate elements in list of (n+1) integers. Every elemnt in range (1,n)
#1.
# for num in nums:
#     idx = abs(num)  # Get the absolute value of the current number
#     if nums[idx] < 0:  # If the value at index `idx` is already negative
#         return idx  # This means `idx` is the duplicate number
#     nums[idx] = -nums[idx]  # Mark the number at index `idx` as visited by negating it
# return len(nums)  # This line is redundant and will never be reached
# This is most optimal with space O(1) and time O(n) but modifies the original array.

#2. create an array of same length initializing all elements as 0
# Space increased to O(n)
# class Solution:
#     def findDuplicate(self, nums: List[int]) -> int:
#         cnt = [0] * (len(nums) + 1)
#         for num in nums:
#             cnt[num] += 1
#             if cnt[num] > 1:
#                 return num
#         return len(nums)

#3. Floyd's Cycle Detection


## Intersection of Two Lists

# lst1 = [1,2,2,2,3,4]
# lst2 = [5]
# i = 0
# j = 0
# ans = []

# while (i<len(lst1) and j<len(lst2)):
#     if lst1[i] == lst2[j]:
#         ans.append(lst1[i])
#         i += 1
#         j += 1
#     elif lst1[i] > lst2[j]:
#         j += 1
#     elif lst1[i] < lst2[j]:
#         i += 1
    
# print(*ans) if ans else print(-1)


## Sort 0's and 1's - Two Pointer Approach

# lst = [1,1,0,1,1,0,0,1,0,0]
# i = 0
# j = len(lst) - 1
# while i <= j:
#     if lst[i] == 1 and lst[j] == 0:
#         lst[i],lst[j] = lst[j],lst[i]
#         i += 1
#         j -= 1
#     elif lst[i] == 0:
#         i += 1
#     elif lst[j] == 1:
#         j -= 1
# print(lst)


## Sort 0's , 1's and 2's - 3 pointer Approach - Move the mid pointer across 
# and check its values with i and k.

# lst = [2, 0, 2, 1, 1, 0, 0, 2, 1, 0]
# low = 0
# mid = 0
# high = len(lst) - 1
# while mid <= high:
#     if lst[mid] == 0:
#         lst[low], lst[mid] = lst[mid], lst[low]  # Swap 0 to the low pointer
#         low += 1
#         mid += 1
#     elif lst[mid] == 1:
#         mid += 1  # Leave 1 in place and move mid pointer
#     else:  # lst[mid] == 2
#         lst[mid], lst[high] = lst[high], lst[mid]  # Swap 2 to the high pointer
#         high -= 1
# print(lst)

# Note - Check these two are also sorting arrays but since there is a 
# certain condition like only 0's,1's or 2's we can sort it in less time than O(nlogn).


## 2-pair Sum

# def two_sum(nums, target):
#     num_map = {}  # Dictionary to store numbers and their indices
#     for i, num in enumerate(nums):
#         complement = target - num
#         if complement in num_map:
#             return [num_map[complement], i]  # Return indices of the two numbers
#         num_map[num] = i  # Store the current number and its index
#     return []  # Return an empty list if no solution exists


## 3-pair Sum - 2 pointer approach for every element in the sorted list

# def three_sum(nums):
#     nums.sort()  # Sort the list
#     result = []
#     for i in range(len(nums)):
#         if i > 0 and nums[i] == nums[i - 1]:  # Skip duplicates
#             continue
#         target = -nums[i]
#         left, right = i + 1, len(nums) - 1
#         while left < right:
#             current_sum = nums[left] + nums[right]
#             if current_sum == target:
#                 result.append([nums[i], nums[left], nums[right]])
#                 left += 1
#                 right -= 1
#                 while left < right and nums[left] == nums[left - 1]:  # Skip duplicates
#                     left += 1
#                 while left < right and nums[right] == nums[right + 1]:  # Skip duplicates
#                     right -= 1
#             elif current_sum < target:
#                 left += 1
#             else:
#                 right -= 1
#     return result


### Binary Search

## Find lower bound of an element in an array: - 
## Lower bound means the smallest element > the target element

# lst = [5,6,7,8,9,10,34,56]
# target = 32
# start = 0
# end = len(lst) - 1
# ans = -1
# while (start <= end):
#     mid = start + ((end -start)//2)
#     if lst[mid] > target:
#         ans = lst[mid]
#         end = mid - 1
#     else:
#         start = mid + 1
# print(ans)

# Similarly can calculate upper bound also. 
# Lower bound means the smallest element > the target element
# Knowing lower and upper bound helps in other ques. like inserting target elememt
# in the sorted array keeping array sorted.

## Finding first occurance of an element in a monotonic array
# My code - works correct but fragile
# lst = [1,1,2]
# key = 2
# start = 0
# end = len(lst) - 1
# while (start < end):
#     mid = (start+end)//2
#     if lst[mid] == key:
#         end = mid
#     elif lst[mid] > key:
#         end = mid - 1
#     else:
#         start = mid + 1
# print(end)

# Corrected code
# lst = [1, 1, 1, 1, 1, 2]
# key = 2
# start = 0
# end = len(lst) - 1
# result = -1
# while start <= end:
#     mid = (start + end) // 2
#     if lst[mid] == key:
#         result = mid
#         end = mid - 1
#     elif lst[mid] > key:
#         end = mid - 1
#     else:
#         start = mid + 1
# print(result)

## Finding peak in mountain array
# lst = [1,2,3,5,4,2]
# start = 0
# end = len(lst) - 1
# ans = -1
# while (start <= end):
#     mid = (start+end)//2
#     if (lst[mid - 1] < lst[mid]) and  (lst[mid] > lst[mid + 1]):
#         ans = lst[mid]
#         break
#     elif lst[mid]<lst[mid+1]:
#         start = mid + 1
#     else:
#         end = mid
# print(ans)

# In sorted rotated array (Array was sorted earlier it was rotated at any index then)
# we can find pivot by BS algo.
# If we are given to find a element in sorted rotated array first find if 
# the element is 1st line or 2nd line
# 1st line condn - (element > arr[0])
# 2nd line condn - (element < arr[-1] or arr[pivot]<element<arr[-1])

# def find_element_in_rotated_array(arr, target):
#     # Step 1: Find the pivot (smallest element)
#     start, end = 0, len(arr) - 1
#     while start < end:
#         mid = (start + end) // 2
#         if arr[mid] > arr[end]:  # Pivot is in the right half
#             start = mid + 1
#         else:  # Pivot is in the left half
#             end = mid
#     pivot = start  # Pivot is the smallest element's index

#     # Step 2: Determine which part of the array to search
#     start, end = 0, len(arr) - 1
#     if target >= arr[pivot] and target <= arr[end]:  # Target is in the right part
#         start = pivot
#     else:  # Target is in the left part
#         end = pivot - 1

#     # Step 3: Perform binary search in the identified range
#     while start <= end:
#         mid = (start + end) // 2
#         if arr[mid] == target:
#             return mid  # Target found
#         elif arr[mid] < target:
#             start = mid + 1
#         else:
#             end = mid - 1

#     return -1  # Target not found


### Pattern - Binary Search on Answers
# Type 1. finding min/max

# Koko eating bananas - Return min integer k such that koko can eat all 
# bananas within h hours.k -> bananas per hour (speed of koko eating bananas)
# Here why end = max(piles) because when max(piles) divided by any element
# of list will give 1.sum = len(list), Take any end > max(piles), will always 
# divide to 1 and sum = len(list)

# piles = [3, 6, 7, 11]
# h = 100
# start = 1
# end = max(piles)
# ans = -1
# while start <= end:
#     mid = (start + end)//2
#     sum = 0
#     for j in piles:
#         import math
#         sum = sum + math.ceil(j/mid)
#         if sum > h:
#             start = mid + 1 
#             break
#     else:
#         ans = mid
#         end = mid - 1   
# print(ans)

# Another variation code for same koko eating bananas
# import math

# def minEatingSpeed(piles, h):
#     start = 1  # Minimum possible eating speed
#     end = max(piles)  # Maximum possible eating speed
#     ans = -1

#     while start <= end:
#         mid = (start + end) // 2  # Current eating speed
#         total_hours = 0

#         # Calculate total hours required at speed `mid`
#         for bananas in piles:
#             total_hours += math.ceil(bananas / mid)

#         # Check if the current speed satisfies the condition
#         if total_hours <= h:
#             ans = mid  # Update the answer
#             end = mid - 1  # Try to find a smaller speed
#         else:
#             start = mid + 1  # Increase the speed

#     return ans

# # Example usage
# piles = [3, 6, 7, 11]
# h = 8
# print(minEatingSpeed(piles, h))  # Output: 4

### Note : Patterns like these how to know to apply BS:
# Check if the range forms a pattern where from a certain element 
# onwards solution is feasible we need to find that element




