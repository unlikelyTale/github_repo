# def foo(*b,**c):
#     print(b)
#     print(type(b))
#     print(c)
#     print(type(c))
#     print(b[1])
#     print(c['name'])

# foo(2,3,4,5,6,name='Raj',hobby='cricket',score=10)


# def foo1(**obj):
#     print(obj['score'])


# name='Raj'
# hobby='cricket'
# score=10

# foo1(name=name,hobby=hobby,score=score)

# string = "abracadabra"
# l = list(string)
# l = str(l)
# print(l)


# students_1 = []
# with open('students.csv') as file:
#     for line in file:  # each content as a string
#         row = line.rstrip().split(',')
#         student = {}
#         student["name"] = row[0]
#         student["house"] = row[1]
#         #print(student)
#         students_1.append(student)

# print('Students_1 : ',students_1)

# students_2 = []
# from csv import reader
# with open('students.csv') as file:
#     reader = reader(file)
#     for line in reader:  # each content as a list
#         # row = line.rstrip().split(',')
#         student = {}
#         student["name"] = line[0]
#         student["house"] = line[1]
#         #print(student)
#         students_2.append(student)

# print('Students_2 : ',students_2)

# a,b,*c = [1,2,3,4,5]
# print(c)

# l = eval(input("Enter a list :"))
# print(type(l))
# print(l)

# l = input("Enter a list :")
# print(type(l))
# print(l)

# cart = [10,20,600,40,50]
# for item in cart:
#     if item >= 500:
#         print("We cannot process this order")
#         break
#     print(item)
# else:
#     print("All items processed successfully.")

# def fun(n1,n2):
#     for i in range(21,-1,-1):
#         if i == n1:
#             print(i)
#             break
#         elif i == n2:
#             print(n2)
#             break
#     else:
#         print(0)


# a = int(input())
# b = int(input())

# fun(a,b)

# s1 = input()
# s2 = input()

# print(s2.title()+s1)

# L = [[None]*(6) for i in range(5)]
# print(L)

# L = [i*(6) for i in range(5)]
# print(L)

# LM= [[i]*(6) for i in range(5)]
# print(LM)

# print([[3]]*6)
# import re

# x = re.search(r"^[a-z][0-9_]+@[a-z]+\.com",input())
# if x:
#     print('valid')
# else:
#     print("Invalid")

# import re

# name = input("Enter your name: ")
# match = re.search("([a-zA-Z]+), ?([a-zA-Z]+)",name)

# last,first = match.groups()
# print(first)

# print(f"Hello {match.groups}")


# import re

# email = input()

# x = re.fullmatch(r"[a-z]+[0-9_]*@gmail\.com",email)

# if x:
#     print("valid")
# else:
#     print("invalid")


# dict = {}
# def fib(n):
#     dict[n] = dict.get(n,0) + 1
#     if n<= 2:
#         return 1
#     else:
#         return fib(n-1)+fib(n-2)

# ans = fib(int(input()))
# print(ans)
# print(dict)
    

# n = [int(i) for i in input().split(',')]
# print(n)
# k=int(input())

# print(n)


# def rotate_arr(arr,k):
#     for j in range(k):
#         temp1 = arr[0]
#         arr[0] = arr[-1]
#         for i in range(1,len(arr)):
#             temp2 = arr[i]
#             arr[i] = temp1
#             temp1 = temp2




# n = eval(input())
# k = int(input())


# rotate_arr(n,k)
# print(n)

# import re
# def valid_zip_code(n):
#     return re.fullmatch("[0-9]+",n)

# inp = input()
# print (True if valid_zip_code(inp) and len(inp) == 5 else False)

# n = input().split()
# start = 0
# end = len(n)-1
# temp = n[0]
# n[0] = n[end]
# n[end] = temp
# for i in range(1,len(n)-1):
#     n[i] = n[i][::-1]
# print(' '.join(n))

# print(__name__)

# s1 = input()
# s2 = input()
# l = list(s1)

# for i in range(len(s1)):
#     l = l + [l[0]]
#     del l[0]
    

#     if s2 in (''.join(l)) :
#         print (True)
#         break

# else:
#     print("Second string not in first string")


# emp_list=[('Ankit',10000),('Rahul',12000),('Sumit',14000),('Dheeraj',21000),('Pavan',11000),('Mohit',13000)]
# sum = 0
# for i in range(len(emp_list)):
#     sum = sum+emp_list[i][1]
# avg = sum//len(emp_list)
# # print(avg)
# ans = []
# for i in range(len(emp_list)):
#     if emp_list[i][1] > avg:
#         ans.append(emp_list[i][0])

# print(ans)


# sum_list = [3,4,9,5,7,6,8]
# ans = 11
# dict = {}
# for i in range(len(sum_list)):
#     if (ans - sum_list[i]) in dict:
#         print((dict[(ans-sum_list[i])],i))
#         break
#     dict[(sum_list[i])] = i


# def freq_cnt(l):
#     bool_list = [False] * len(l)
#     for i in range(len(l)):
#         if bool_list[i]:
#             continue
#         cnt = 1
#         for j in range(i+1,len(l)):
#             if l[j] == l[i]:
#                 cnt = cnt + 1
#                 bool_list[j] = True
#         print((l[i],cnt))


# if __name__ == "__main__":
#     list = [10,5,5,15,10,15,5]
#     freq_cnt(list)


# def freq_cnt(list):
#     dict = {}
#     for i in list:
#         dict[i] = dict.get(i,0) + 1
#     # for x,y in dict.items():
#     #     print (x,y)
#     max1 = max([x for x in dict.values()])
#     min1 = min([x for x in dict.values()])
    
    
#     for x,y in dict.items():
#         if y == max1:
#           print(x ,end=' ')
#         elif y == min1:
#           print(x)



# if __name__ == "__main__":
#     list = [10,5,5,15,10,5]
#     freq_cnt(list)

    # max = max([x for x in dict.values()])
    # min = min([x for x in dict.values()])
    
    
#   for x,y in dict.items():
#       if y == max:
#           print(x ,end=' ')
#       elif y == min:
#           print(x)


# def rev_list(lst,low,high):
#     if low<high:
#         temp = lst[low]
#         lst[low] = lst[high]
#         lst[high] = temp
#         low = low + 1
#         high = high - 1
#         rev_list(lst,low,high)



# if __name__ == "__main__":
#     inp_list = [1,2,3,4,5]
#     n = len(inp_list)-1
#     rev_list(inp_list,0,n)
#     print(inp_list)

# Selection Sort

# def sort_list(lst,n):
#     for i in range (n):
#         min = i
#         for j in range(i+1,n+1):
#             if lst[j] < lst[min]:
#                 min = j
#         lst[i],lst[min] = lst[min],lst[i]
#     return lst




# if __name__ == "__main__":
#     inp_list = [6,4,8,1,3,9,2,1,2]
#     n = len(inp_list)-1
#     print(sort_list(inp_list,n))


# Insertion Sort

# def sort_list(lst,n):
#     for i in range (1,n+1):
#         for j in range (i,0,-1):
#             if lst[j]<lst[j-1]:
#                 lst[j],lst[j-1] = lst[j-1],lst[j]
#     return lst


# if __name__ == "__main__":
#     inp_list = [6,4,8,1,3,9,2,1,2]
#     n = len(inp_list)-1
#     print(sort_list(inp_list,n))


# def rem_dupl(lst,n):
#     ans = 1
#     for i in range (1,n+1):
#         if lst[i] != lst[i-1]:
#             ans = ans + 1
#             lst[ans-1] = lst[i]
#     return (ans,lst)


# if __name__ == "__main__":
#     inp_list = [1,1,2,3,4,5,5,5,6,7,7,7,8,8,8]
#     n = len(inp_list)-1
#     ans,lst = rem_dupl(inp_list,n)
#     print(ans)
#     print(lst)


# inp_list = [1,1,0,2,3,4,0,5,0]
# for inp in inp_list:
#     if inp == 0:
#         inp_list.remove(inp)
#         inp_list.append(inp)
# print(inp_list)


# inp_list1 = [1,6,3,8,9,4,5,45,6,6]
# inp_list2 = [4,5,1,25,43,3,4,3,5,6]
# un_list = []
# i = 0
# j = 0
# inp_list1 = sorted(inp_list1)
# inp_list2 = sorted(inp_list2)
# while (i <= len(inp_list1)-1 and j <= len(inp_list2)-1):
#     if inp_list1[i] > inp_list2[j]:
#         j = j + 1
#     elif inp_list1[i] < inp_list2[j]:
#         i = i + 1
#     elif inp_list1[i] not in un_list:
#         un_list.append(inp_list1[i])
#         i = i + 1
#         j = j + 1
# print(un_list)


# def max_1(lst,n):
#     dict = {}
#     for i in lst:
#         dict[i] = dict.get(i,0) + 1
#     for element,freq in dict.items():
#         if freq == 1:
#             return element

# if __name__ == "__main__":
#     arr = [4,1,2,1,2,4,6,6,8]
#     n = len(arr)
#     print(max_1(arr,n))


# lst = [4,8,1,5,9,0,3,6]
# lst = sorted(lst)
# print(lst)
# i = 0
# j = 0
# while i < len(lst) and j < len(lst):
#     while lst[j] % 2 != 0:
#         j = j+1
#     while lst[i] % 2 == 0:
#         i = i + 1
#     if i < j:
#         lst[i],lst[j] = lst[j],lst[i]
#         i = i +1
#     j = j+1
    


    
# print(lst)

# lst = [1,2,3,4,5,6]
# n= len(lst)
# def fun(lst,n):
#     if n%2 == 0:
#         mid = n // 2
#         k = mid - 1
#         l=mid
#     else:
#         mid = n // 2
#         k = mid - 1
#         l=mid + 1
#     i = 0
#     n = n - 1 
#     while i<=k:
#         lst[i],lst[k] = lst[k],lst[i]
#         i = i + 1
#         k = k - 1

#     while l<=n:
#          lst[l],lst[n] = lst[n],lst[l]
#          l = l + 1
#          n = n - 1
# fun(lst,n)
# print(lst)


# lst = [-2,3,0,-4,5]

# lst.sort(key = lambda x : x*x)
# print(lst)

# import re
# lst = ['5','6','7','8','','0']
# print([int(i) for i in list(filter(lambda x : re.search("[0-9]+",x),lst))])

# from test3 import var as v
# # print(__name__)
# # print (v)
# print("This is executable file.")

# a,b = 'std'.split('.')
# print(b)


# def fun(a,b,c):
#     return lambda x:a*x*x+b*x+c
# res = fun(1,2,3)
# res = res(5)
# print(res)


# limit = int(input())
# a,b,c = 1,1,1
# while c<= limit:
#     if c*c == a*a+b*b:
#         print(a,' ',b,' ',c)
#         c = c + 1
#         print('c is',c)
#         continue
#     elif c*c > a*a+b*b:
#         if a == b:
#             b = b + 1
#             print('b is',b)
#             continue
#         elif a<b:
#             a = a + 1
#             print('a is',a)
#             continue
#     elif c*c < a*a+b*b:
#         c = c + 1
#         print('c is',c)
#         continue


# ls = ['a','b','c']
# print(('').join(ls))

# str = input()
# n = 0
# ls = []
# def take(str,n,ls):
#     if n == len(str):
#         print(('').join(ls))
#     else:
#         ls.append(str[n])
#         take(str,n+1,ls)
#         ls.pop()
#         take(str,n+1,ls)
# take(str,n,ls)


# Command line args--


# import argparse
# parser = argparse.ArgumentParser()
# parser.add_argument('-echo',default=1,type = int)
# parser.add_argument('-echo1',default=1,type = int)
# parser.add_argument('-echo2',default=1,type = int)
# parser.add_argument('-echo3',default=1,type = int)
# prog_args = vars(parser.parse_args())
# print(prog_args)


# print(isinstance(5,(str,int)))


# low = int(input())
# high = int(input())
# num = '123456789'
# ls = []

# for i in range(0,10):
#     for j in range(0,10):
#         if j > i:
#             if int(num[i:j]) > low and int(num[i:j]) < high:
#                 ls.append(int(num[i:j]) )

# print(ls)

# a = [1,2,3,4]
# b=a
# b[0] = 5
# print(a)

# class Myrange():
#     def __init__(self,start,end):
#         self.value = start
#         self.end = end
    
#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.value > self.end:
#             raise StopIteration
#         else:
#             current = self.value
#             self.value += 1
#             return current
        
# nums = Myrange(1,5)
# # for i in nums:
# #     print(i)

# print(next(nums))



# Generators

# def my_range(start,end):
#     while start<=end:
#         yield start
#         start += 1


# nums = my_range(1,6)
# for i in nums:
#     print(i)

# Returning function as Argument (Decorator Intro)

# def html_tag(tag):
    
#     def wrap_text(msg):
#         print(f"<{tag}>{msg}</{tag}>")
    
#     return wrap_text

# print_h1 = html_tag('h1')
# print_h1('Hi,All')
# print_h1('Hi,Everyone')

# def calculate_rectangle_area(length, width):
#     if isinstance(length,str) or isinstance(width,str):
#         raise TypeError("Both length and width needs to be numbers")
#     elif length < 0 or width < 0:
#         raise ValueError("Length and width must be positive numbers.")


#     return length * width

# # Test the function
# try:
#     area = calculate_rectangle_area(5,-4)  # Trying to calculate with negative width
# except (ValueError,TypeError) as e:
#     print("Error:", e)
# else:
#     print("Area of the rectangle:", area)

# def fun(*kwargs):
#     print(kwargs)

# fun(name = 'Ankit',marks = 4)
# fun(2,3,4)

# people = [input().split() for i in range(int(input()))]
# print(people)
# people.sort(key = lambda x:int(x[2]))
# print(people)
# for p in people:
#     print (p)

# Decorator

# def person_lister(f):
#     def inner(people):
#         # complete the function
#         people.sort(key = lambda x:int(x[2]))
#         print(people)
#         for person in people:
#             f(person)
#             # print (("Mr. " if person[3] == "M" else "Ms. ") + person[0] + " " + person[1])
        
            
#     return inner

# @person_lister
# def name_format(person):
#     return (("Mr. " if person[3] == "M" else "Ms. ") + person[0] + " " + person[1])

# people = [input().split() for i in range(int(input()))]
# print(people)
# print(name_format(people))


# import random
# import sys
# inp = ['Ankit','Sonu','Situ']
# def list_gen(num) :
#     for i in range (num):
#         person = {'id' : i,'name' : random.choice(inp)}
#         yield person


# people = list_gen(5)
# print(sys.getsizeof(people))
# for p in people :
#     p['name'] = p['name'] + 'JAZZ'
#     print(p)


# print(*[1,2,3,4],sep = '\n')

# def f(*b):
#     print(b)

# f([1,2,3,4],[11,12])
# import random
# print(random.randint(100000,999999))

# import random
# ls = []
# for i in range(int(input())):
#     ls.append(str(random.randint(0,9)))
# res = int(''.join(ls))
# print(res)


# m = int(input())
# n = int(input())
# def fun(m,n):
#     for i in range(1,n+1):
#         print(f"{m}*{i}={m*i}")

# fun(m,n)

# def generate_html_template(title, body):
#     template = f"""
#     <!DOCTYPE html>
#     <html lang="en">
#     <head>
#         <meta charset="UTF-8">
#         <meta name="viewport" content="width=device-width, initial-scale=1.0">
#         <title>{title}</title>
#     </head>
#     <body>
#         <h1>{title}</h1>
#         <p>{body}</p>
#     </body>
#     </html>
#     """
#     return template

# # Example usage:
# title = "My HTML Template"
# body = "This is the body of my HTML template. It can contain any content you want."
# html_content = generate_html_template(title, body)

# # Write the HTML content to a file
# with open("template.html", "w") as f:
#     f.write(html_content)

# print("HTML template created successfully!")


# def f(str):
#     if len(str) == 10:
#         return ('+91' + ' '+str[0:5]+ ' ' + str[5:10])
#     elif len(str) == 11:
#         return ('+91'+ ' '+str[1:6] +' '+ str[6:11])
#     elif len(str) == 12:
#         return ('+91' + ' '+str[2:7] +' '+ str[7:12])
# ls = []
# for i in range(int(input("Enter a number: "))):
#     ls.append(input())
# ls.sort(key = lambda x:int(x[-10:-1]))
# for ls in list(map(f,ls)):
#     print(ls)

# ls = [-6,-5,-2,0,1,2,3,4]
# i = 0
# j = len(ls)-1
# ans_ls = []
# while i<=j:
#     if abs(ls[i]) > abs(ls[j]):
#         ans_ls.append(ls[i])
#         i = i + 1
#         continue
#     elif abs(ls[i]) < abs(ls[j]):
#         ans_ls.append(ls[j])
#         j = j - 1
#         continue
#     elif abs(ls[i]) == abs(ls[j]) and i!=j:
#         ans_ls.append(ls[i])
#         ans_ls.append(ls[j])
#         i = i+1
#         j = j-1
#         continue
#     elif i==j:
#         ans_ls.append(ls[i])
#         i=i+1
# ans_ls = ans_ls[::-1]
# print((list(map(lambda x:x*x,ans_ls))))



# ls=[1,2,3]
# def fun(ls1):
#     ls1[1] = 5
#     print(ls1)

# fun(ls)
# print(ls)

# import datetime

# def outer_fun(original_fun):
#     def inner_fun(a,b):
#         current_time_1 = datetime.datetime.strptime(datetime.datetime.now().strftime("%H:%M:%S"),"%H:%M:%S").time()
#         print(current_time_1)
#         original_fun(a,b)
#         current_time = datetime.datetime.strptime(datetime.datetime.now().strftime("%H:%M:%S"),"%H:%M:%S").time()
#         print(current_time)
#     return inner_fun

# @outer_fun
# def add(a,b):
#     print(a+b)

# add(4,5)


# ls = [5,4,3,2,1,6,7,8,9,10]
# # gen = (ele for ele in ls)
# # print(next(gen))
# # print(next(gen))
# def gen_fun():
#     cnt = 0
#     print("Starting Generator...")
#     for ele in ls:
#         cnt = cnt+1
#         yield ele
#     print(f"Completed with count {cnt}")
# gen = gen_fun()
# for i in gen:
#     print(i)

# print(next(gen_fun))
# print(next(gen_fun))
# print(next(gen_fun))
# print(next(gen_fun))
# print(next(gen_fun))

# try:
# age = int(input())
# if age < 0:
#     raise ValueError
#     print("Valid Age")
# except ValueError as e:
#     print(e)
    #print(f"Age is {age},needs to be positive")

# ls1 = [1,2,3]
# ls2 = ls1
# ls1.append(4)
# print(ls1)
# print(ls2)


# str = 'redder'
# str = str[1:-1]
# print(str)

# my_dict = {'b': 3, 'a': 1, 'c': 2}

# # Sort by keys
# sorted_keys = sorted(my_dict)
# print(sorted_keys)



# print(list(dict([('a',1),('b',5)]).values()))

# my_dict = {'b': 3, 'a': 1, 'c': 2}
# print(type(my_dict.items()))
# for k in my_dict.items():
#     print(type(k))

# import datetime as dt
# dt1 = dt.datetime(2016,2,24)
# dt_format = dt1.strftime("%m-%d-%y")
# print(dt1)
# print(dt_format)



# var_str = 'ne*wedh$frgh'
# var_ls = list(var_str)

# i = 0
# j = len(var_str) - 1

# while i<j:
#     if 97<ord(var_ls[i])<122 and  97<ord(var_ls[j])<122:
#         k = var_ls[i]
#         var_ls[i] = var_ls[j]
#         var_ls[j] = k
#         i = i + 1
#         j = j - 1
#     elif ord(var_ls[i])>122 or ord(var_ls[i])<97:
#         i = i + 1
#     elif ord(var_ls[j])>122 or ord(var_ls[j])<97:
#         j = j - 1 

# ans = str(var_ls)      
# print(ans)


# ls = [5,5,5]
# ls1 = [[j,i+1] for i,j in enumerate(ls)]
# print(str(ls1[-1][0])+str(ls1[-1][1]))



# def foo(a,*b,**c):
#     print(a)
#     print(b)
#     print(type(b))
#     print(c)
#     print(type(c))
#     print(b[1])
#     print(c['name'])

# foo(2,3,4,5,6,name='Raj',hobby='cricket',score=10)

# ls = [9,10,11,12]

# Packing and Unpacking Lists
# def unpacking_example(a, b, c, d):
#     print(a, b, c, d)

# # Packing a list
# my_list = [1, 2, 3, 4]
# # Unpacking the list into function arguments
# unpacking_example(*my_list)

# # Packing and Unpacking Dictionaries
# def unpacking_dict_example(name, age, hobby):
#     print(f"Name: {name}, Age: {age}, Hobby: {hobby}")

# # Packing a dictionary
# my_dict = {'name': 'Alice', 'age': 30, 'hobby': 'reading'}
# # Unpacking the dictionary into function arguments
# unpacking_dict_example(**my_dict)

# # Packing with *args and **kwargs
# def packing_example(*args, **kwargs):
#     print("args:", args)
#     print("kwargs:", kwargs)

# # Using the function with multiple arguments
# packing_example(1, 2, 3, name='Bob', age=25)

# # Combining both packing and unpacking
# def combined_example(a, b, *args, **kwargs):
#     print(a, b)
#     print("args:", args)
#     print("kwargs:", kwargs)

# # Using the function with a combination of arguments
# combined_example(1, 2, 3, 4, 5, name='Charlie', age=35, hobby='cycling')



# Function that accepts an arbitrary number of arguments
# def unpacking_example(*args):
#     for arg in args:
#         print(arg)

# # Example lists of varying lengths
# my_list1 = [1, 2, 3, 4]
# my_list2 = [5, 6, 7]
# my_list3 = [8, 9]

# # Unpacking the lists into function arguments
# unpacking_example(my_list1,my_list2)
# unpacking_example(*my_list2)
# unpacking_example(*my_list3)


# str = 'abcdefghij'
# print(str[0:3])

# def wrap(string, max_width):
#     result = ""
#     for i in range(0, len(string), max_width):
#         result += string[i:i+max_width] + '\n'
#     return result

# # Example usage
# str = 'abcdefghij'
# print(wrap(str, 4))



# thickness = int(input()) #This must be an odd number
# c = 'H'

# # Top Cone
# for i in range(thickness):
#     print((c * i).rjust(thickness - 1) + c + (c * i).ljust(thickness - 1))


# for i in range(thickness + 1):
#     #print(c*i).rjust(1) + c + 
#     print((c * thickness).center((thickness*2)-1))


# print(len('HHHHHHHHHHHHHHHHHHHHHHHHH'))


# columns = ['a','b','c']
# processed_line = ";".join(columns[1:]).strip()
# print(processed_line)



# import numpy as np
# lst = np.array(['Bob'],dtype = str)
# print(id(lst))
# print(lst)
# lst = np.append(lst,['Ankit','Ram'])
# print(id(lst))
# print(lst)
    
#Inserts in np arrays are not in-place, a new array is created.Arrays are fixed size in np.

# lst = ['Bob']
# print(id(lst))
# lst.append('Ankit')
# print(id(lst))

# In-place update

# num_days = int(input("How many days :"))

# lst = []
# for i in range(1,num_days+1):
#     ele = int(input(f"Temperature in day {i} :"))
#     lst.append(ele)

# avg_temp = sum(lst)/len(lst)
# print(f"Average Temp is {avg_temp}")

# for i,j in enumerate(lst):
#     if j>avg_temp:
#         print(f"Day {i+1}'s temp is higher than average")


# lst = []
# print(id(lst))  
# lst.append(1)
# lst.append(2)
# print(id(lst))
# print(lst.__sizeof__())

# x =10003
# y = 10003
# print(id(x))
# print(id(y))

# def add_two_to_list(my_list = []):
#     my_list.append(2)
#     return my_list

# first_call = add_two_to_list()
# print(first_call)
# print(id(add_two_to_list))
# second_call = add_two_to_list()
# print(second_call)
# print(id(add_two_to_list))


# t =1,[1,2]
# t[1] += [3,4]

# print(t)

# try:
#     # Code that might raise an exception
#     t = 1, [1, 2]
#     t[1] = t[1] + [3, 4]  # This will raise an exception because tuples are immutable
# except TypeError as e:
#     # Handle the exception
#     print(f"TypeError occurred: {e}")
# except Exception as e:
#     # Handle any other exceptions
#     print(f"An unexpected error occurred: {e}")
# finally:
#     # Code that will always execute, regardless of whether an exception occurred
#     print("Execution completed.",t)



# def fun(a):
#     a = 25
#     return a

# b =20
# c = fun(b)
# print(b)
# print(c)

# my_dict = dict(Ron = 101, Harry = 102, Hermione = 103)
# print(my_dict)

# print(type(my_dict.items()))

# # print(dir(my_dict.items()))

# # print(hasattr(my_dict.items(), '__iter__')) ## To check if object is iterable

# print(hasattr([2,3,4], '__iter__'))

# l = [1,2,3]
# s = '-'.join([str(i) for i in l])
# print(s)


# def fun(inp):
#     try:
#         5/inp
#     except:
#         raise ZeroDivisionError("Do not divide by zero")
#     finally:
#         print("This will always execute")

# try:
#     fun(2)
# except ZeroDivisionError as e:
#     print(f"Error occurred: {e}")



# try:
#     5/0
# except ZeroDivisionError as e:
#     print(f"Error occurred: {e}")



# arg = [2,3,4]
# print(type(*arg))



# import logging
# #import datetime

# # Configure the logging
# logging.basicConfig(
#     level=logging.DEBUG,  # Set the logging level
#     format='%(asctime)s - %(levelname)s - %(message)s',  # Define the log message format
#     #filename=f'app{datetime.datetime.now()}.log',  # Log messages will be written to this file
#     filename='logging_new.log',
#     filemode='a'  # Overwrite the log file each time the script runs
# )

# # Example usage of logging
# def divide(a, b):
#     logging.info(f"Attempting to divide {a} by {b}")
#     try:
#         result = a / b
#         logging.debug(f"Division successful: {result}")
#         return result
#     except ZeroDivisionError as e:
#         logging.error("Division by zero error occurred")#, exc_info=True)
#         return None

# # Test the logging
# divide(10, 5)  # Successful division
# divide(10, 0) 



# arr = [5]
# print(arr[1:])

# x = [1,2,3,4]
# print(id(x))
# x = [5,6,7]
# print(id(x))

# for i in range(1,1,1):
#     print(i)


# var = 10  # Global variable

# def my_function():
#     x = var + 15  # Local variable
#     print("Local variable :",x)  # Access global variable

# my_function()
# print("Global variable :",var)

# a = str(input("Enter a char :"))
# if a > 'a' and a < 'z':
#     print("Lower Case")
# elif a > 'A' and a < 'Z':
#     print("Upper Case")
# elif a > '0' and a < '9':
#     print("Digit")
# else:
#     print("Enter Valid")


# inp = int(input("Enter an input number :"))
# product = 1
# sum = 0
# while (inp > 0):
#     digit = inp % 10
#     product = product * digit
#     sum = sum + digit
#     inp = inp // 10

# print(f"Product is {product} and sum is {sum} and diff is {product - sum}")


# inp = int(input("Enter an input number :"))
# bin_int = bin(inp)[2:]
# cnt = 0
# for i in bin_int:
#     if i == '1':
#         cnt = cnt+1
# print('Power of 2') if cnt == 1 else print('Not power of 2')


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

# lst = [1,2,3,4]
# string = 'abcd' 
# print(lst[::-1])
# print(string[::-1])


# Unique no. of Occurances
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

# di = {1:2,3:4}
# print(type(list(di.values())))
# print(list(di.values()))


# lst1 = [1,2,2,2,3,4]
# lst2 = [2,2,3,3]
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
    
# print(*ans)
        

# lst1 = [1,2,3,4,5,6]
# def fun(*lst):
#     print(lst)

# fun(*lst1)

# lst = [1,1,0,1,1,0,0,1,0,0]
# i = 0
# j = len(lst) - 1
# while i <= j:
#     if lst[i] == 1 and lst[j] == 0:
#         lst[i],lst[j] = lst[j],lst[i]
#         i += 1
#         j -= 1
#     if lst[i] == 0:
#         i += 1
#     if lst[j] == 1:
#         j -= 1
# print(lst)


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


 
# num = int(input("Enter no. of elements in the List:"))
# lst = []
# for _ in range(1,num+1):
#     if _ == 1:
#         lst.append(int(input(f"Enter 1st element:")))
#     elif _ == 2:
#         lst.append(int(input(f"Enter 2nd element:")))
#     elif _ == 3:
#         lst.append(int(input(f"Enter 3rd element:")))
#     else:
#         lst.append(int(input(f"Enter {_}th element:")))
# print(lst)


# nums = [1,6,7,3]
# freq = [[] for i in range(len(nums) + 1)]
# print(freq[2])

# from collections import defaultdict
# a = defaultdict(set)
# a[1].add(1)
# a[1].add(4)
# print(a)

# a = dict()
# a[1] = set()
# ans = 5
# if ans in a.get(1,0):
#     print(ans)
# else:
#     print('Not there')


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

# print(ord('b'))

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
#     # if len(cnt_dict) <= basket:
#     max_length = max(max_length,(r-l+1))
# print(max_length)

# from collections import defaultdict
# s = 'bbbacaacbb'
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


# ls = [7,1,5,3,6,4]
# l = 0
# ans = 0
# for r in range(1,len(ls)):
#     if ls[r] < ls[l]:
#         l = r
#     elif ls[r] >= ls[l]:
#         ans = max(ans,(ls[r] - ls[l]))
# print(ans)
    

# Subarray sum equals to k
# ls = [1,-1,1,1,1,1]
# k = 3
# sum = 0
# cnt = 0
# map_dict = dict({0:1})
# for r in range(len(ls)):
#     sum = sum+ls[r]
#     if (k-sum) in map_dict:
#         cnt = cnt + map_dict[(k-sum)]
#     map_dict[sum] = map_dict.get(sum,0) + 1
# print(cnt)




    # def evalRPN(self, tokens: List[str]) -> int:
    #     ls = []
    #     operators = {'+':'+','-':'-','*':'*','/':'//'}
    #     for i in tokens:
    #         if i not in operators:
    #             ls.append(i)
    #         else:
    #             ans = eval(f'{ls[-2]} {operators[i]} {ls[-1]}')
    #             ls.pop()
    #             ls.pop()
    #             ls.append(ans)
    #     return ls[-1]

# print(eval("5 / 2"))   # 2.5 (float division)
# print(eval("5 // 2")) 


# import collections

# # dq = collections.deque([1, 2, 3, 3, 4, 2, 4])
# # dq = collections.deque('abs')
# dq = collections.deque((('a',23),('b',25)))

# # Accessing elements by index
# print(dq[0])  
# print(dq[-1]) 
# print(dq)
# dq.append('dual')
# dq.appendleft('single')
# print(dq)
# print(type(dq))
# # Finding the length of the deque
# print(len(dq))
    

# pos = [5,7,3]
# speed = [3,2,6]
# ls = [[p,s] for p,s in zip(pos,speed)]
# print(sorted(ls,reverse = True))

# nums = [4,6,2]
# print(any(x > 5 for x in nums))
# gen = (x > 5 for x in nums)
# print(next(gen))
# print(next(gen))
# print(next(gen))


# Generator Expression
# (expression for item in iterable if condition)
# List comprehension
# squares_list = [x * x for x in range(5)]
# print(squares_list)  # [0, 1, 4, 9, 16]

# # Generator expression
# squares_gen = (x * x for x in range(5))
# print(squares_gen)   # <generator object ...>
# print(next(squares_gen))  # 0
# print(next(squares_gen))  # 1

# List comprehension builds a full list in memory.

# Generator expression produces elements lazily when you iterate over it.

#  Why Use Generators?
# They save memory — especially when working with large sequences.
# Instead of storing millions of elements in a list, you compute them on the fly.

# import sys
# large_list = [x for x in range(1000000)]
# large_gen = (x for x in range(1000000))

# print(sys.getsizeof(large_list))  # ~8MB
# print(sys.getsizeof(large_gen))   # ~112 bytes



# matrix = [[1,0,1,0,1],[1,0,1,1,1],[1,1,1,1,1],[1,0,0,1,0]]
# print(matrix[3][1])
# rows = len(matrix)
# cols = len(matrix[0])
# # pref_sum_mat = [[0]*cols for _ in range(rows)] -- creates deep copy
# # pref_sum_mat = [[0]*cols]*rows -- creates shallow copy
# pref_sum_mat = []
# for _ in range(rows):  # Also creates deep copy
#     pref_sum_mat.append([0]*cols)
# print(pref_sum_mat)
# for i in range(rows):
#     for j in range(cols):
#         if i == 0:
#             pref_sum_mat[i][j] = matrix[i][j]
#         else :
#             if matrix[i][j] == 0:
#                 pref_sum_mat[i][j] = 0
#             else:
#                 pref_sum_mat[i][j] = matrix[i][j] + pref_sum_mat[i-1][j]

# print(pref_sum_mat)


# import sys

# print("Enter something (Ctrl+D to stop):")
# data = input()
# print("You typed:")
# print(data)

# print("Hell\\noo\nWorld")

# def multiply(f_num,s_num):
#     return f_num * s_num
# def division(f_num,s_num):
#     return f_num / s_num

# print(type(multiply))










