# # # # # # # # # # # # # # # # # # # # # # # # import sys
# # # # # # # # # # # # # # # # # # # # # # # # a=[10,"20",3.4j,"bye","200000000"]
# # # # # # # # # # # # # # # # # # # # # # # # print(a)
# # # # # # # # # # # # # # # # # # # # # # # # print("list",  type(a))
# # # # # # # # # # # # # # # # # # # # # # # # for b in a:
# # # # # # # # # # # # # # # # # # # # # # # #     print(type(b),id(b)," size ",sys.getsizeof(b))

# # # # # # # # # # # # # # # # # # # # # # # # a.append("appended")
# # # # # # # # # # # # # # # # # # # # # # # # print(a)
# # # # # # # # # # # # # # # # # # # # # # # a=[1,2]
# # # # # # # # # # # # # # # # # # # # # # # b=a
# # # # # # # # # # # # # # # # # # # # # # # c=a.copy()
# # # # # # # # # # # # # # # # # # # # # # # b.append(3)
# # # # # # # # # # # # # # # # # # # # # # # print(a)
# # # # # # # # # # # # # # # # # # # # # # # c.append("wowww")
# # # # # # # # # # # # # # # # # # # # # # # print(a)
# # # # # # # # # # # # # # # # # # # # # # import copy
# # # # # # # # # # # # # # # # # # # # # # a = [[1,2],[3,4]]
# # # # # # # # # # # # # # # # # # # # # # s = a.copy()
# # # # # # # # # # # # # # # # # # # # # # d = copy.deepcopy(a)
# # # # # # # # # # # # # # # # # # # # # # s[0].append(99)
# # # # # # # # # # # # # # # # # # # # # # print(a) 
# # # # # # # # # # # # # # # # # # # # # def add_item(lst=None):
# # # # # # # # # # # # # # # # # # # # #     lst=lst or []
# # # # # # # # # # # # # # # # # # # # #     lst.append(1)
# # # # # # # # # # # # # # # # # # # # #     return lst
# # # # # # # # # # # # # # # # # # # # # a=[0]
# # # # # # # # # # # # # # # # # # # # # b=a
# # # # # # # # # # # # # # # # # # # # # a.append(5)
# # # # # # # # # # # # # # # # # # # # # print(a)
# # # # # # # # # # # # # # # # # # # nest=[11,2,[3,4]]
# # # # # # # # # # # # # # # # # # # print(nest[2][0])
# # # # # # # # # # # # # # # # # # a=[1001,12,3,4,4.1]
# # # # # # # # # # # # # # # # # # a.sort()
# # # # # # # # # # # # # # # # # # print(a)
# # # # # # # # # # # # # # # # # # a=[1,2]
# # # # # # # # # # # # # # # # # # a.append([3,4])
# # # # # # # # # # # # # # # # # # print(a)
# # # # # # # # # # # # # # # # # # a=[1,2]
# # # # # # # # # # # # # # # # # # a.extend([3,4])

# # # # # # # # # # # # # # # # # # print(a)
# # # # # # # # # # # # # # # # # # a.insert(2,99)

# # # # # # # # # # # # # # # # # # print(a)
# # # # # # # # # # # # # # # # # a=[1,2,3,4,5,6,7,7,2,3,4,5]
# # # # # # # # # # # # # # # # # a.pop(1)
# # # # # # # # # # # # # # # # # print(a)
# # # # # # # # # # # # # # # # # a.remove(5)
# # # # # # # # # # # # # # # # # print(a)

# # # # # # # # # # # # # # # # # print(a.count(7))
# # # # # # # # # # # # # # # # # print(a)
# # # # # # # # # # # # # # # # data=[(1,3),(2,1),(1,4)]
# # # # # # # # # # # # # # # # data.sort(key=lambda x:x[1])
# # # # # # # # # # # # # # # # print(data)
# # # # # # # # # # # # # # # # data.sort(reverse=True)
# # # # # # # # # # # # # # # # print(data)
# # # # # # # # # # # # # # # words = ["banana","fig","apple","pig"]
# # # # # # # # # # # # # # # words.sort(key=len) 
# # # # # # # # # # # # # # # print(words)
# # # # # # # # # # # # # # nested = [[1,2],[3,4]]
# # # # # # # # # # # # # # flat = [x for sub in nested for x in sub]  
# # # # # # # # # # # # # # print(flat)
# # # # # # # # # # # # # def rotate(lst,k):
# # # # # # # # # # # # #     k%=len(lst)
# # # # # # # # # # # # #     return lst[-k:] + lst[:-k]
# # # # # # # # # # # # # print(rotate([1,2,3,4,5],3))

# # # # # # # # # # # # # def second_largest(lst):
# # # # # # # # # # # # #     return sorted(set(lst))[-3]
# # # # # # # # # # # # # print(second_largest([2,3,4,56,134]))
# # # # # # # # # # # # def pair_sum(lst,target):
# # # # # # # # # # # #     seen,result=set(),[]
# # # # # # # # # # # #     for x in lst:
# # # # # # # # # # # #         if target -x in seen:
# # # # # # # # # # # #             result.append((target-x,x))
# # # # # # # # # # # #         seen.add(x)
# # # # # # # # # # # #     return result
# # # # # # # # # # # # print(pair_sum([4,5,6,7,8,9,3,4],11))
# # # # # # # # # # # def chunks(lst,n):
# # # # # # # # # # #     return [lst[i:i+n] for i in range(0,len(lst),n)]

# # # # # # # # # # # print(chunks([1,2,3,4,5,6,7,8,8989], 5))
# # # # # # # # # # # nums = list(map(int, ["1","2","3"]))
# # # # # # # # # # # print(nums)
# # # # # # # # # # a, *b, c = [1,2,3,4,5]
# # # # # # # # # # print(a,b,c)
# # # # # # # # # lst=[2,3]
# # # # # # # # # lst[0], lst[1] = lst[1], lst[0]
# # # # # # # # # print(lst)
# # # # # # # # squares = [x**2 for x in range(10) if x % 2 == 0]
# # # # # # # # print(squares)
# # # # # # # triplets = [(a,b,c) for a in range(1,20) for b in range(a,20) for c in range(b,20) if a**2+b**2==c**2]
# # # # # # # print(triplets)
# # # # # # # print([1,2] == [1,2]) 
# # # # # # # print([1,2] is [1,2]) 
# # # # # # def merge_sorted(a, b):
# # # # # #     i = j = 0
# # # # # #     result = []
# # # # # #     while i < len(a) and j < len(b):
# # # # # #         if a[i] <= b[j]: result.append(a[i]); i += 1
# # # # # #         else: result.append(b[j]); j += 1
# # # # # #     return result + a[i:] + b[j:]
# # # # # def majority(lst):
# # # # #     count, candidate = 0, None
# # # # #     for x in lst:
# # # # #         if count == 0: candidate = x
# # # # #         count += 1 if x == candidate else -1
# # # # #     return candidate
# # # # def is_palindrome(lst):
# # # #     return lst == lst[::-1]
# # # def missing(lst, n):
# # #     return n*(n+1)//2 - sum(lst)
# # def kadane(lst):
# #     max_sum = cur = lst[0]
# #     for x in lst[1:]:
# #         cur = max(x, cur + x)
# #         max_sum = max(max_sum, cur)
# #     return max_sum
# def bubble_sort(lst):
#     n = len(lst)
#     for i in range(n):
#         for j in range(n-i-1):
#             if lst[j] > lst[j+1]:
#                 lst[j], lst[j+1] = lst[j+1], lst[j]
#     return lst