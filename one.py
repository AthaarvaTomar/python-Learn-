# # # # # # # # # # # # # # # this is the file of second phase

# # # # # # # # # # # # # # #list statics (SUM,MEAN,MIN, MAX )

# # # # # # # # # # # # # # n = int (input("Enter the number of element"))

# # # # # # # # # # # # # # numbers = []

# # # # # # # # # # # # # # for i in range(n):
# # # # # # # # # # # # # #     num = int (input("Enter number:"))
# # # # # # # # # # # # # #     numbers.append(num)
    
# # # # # # # # # # # # # #     total = sum(numbers)
# # # # # # # # # # # # # #     mean = total/n

# # # # # # # # # # # # # #     print("sum = ",total)
# # # # # # # # # # # # # #     print("Mean = ",mean)
# # # # # # # # # # # # # #     print("Minimum",min(numbers))
# # # # # # # # # # # # # #     print("Maximum",max(numbers))

# # # # # # # # # # # # # #Find the greatest element and print its index
# # # # # # # # # # # # # n = int(input("Enter number of elements "))

# # # # # # # # # # # # # numbers = []

# # # # # # # # # # # # # for i in range(n):
# # # # # # # # # # # # #     num = int(input())
# # # # # # # # # # # # #     numbers.append(num)

# # # # # # # # # # # # # largest = numbers[0]
# # # # # # # # # # # # # index = 0

# # # # # # # # # # # # # for i in range(n):
# # # # # # # # # # # # #     if numbers[i] > largest:
# # # # # # # # # # # # #         largest = numbers[i]
# # # # # # # # # # # # #         index = i

# # # # # # # # # # # # # print("Greatest element =", largest)
# # # # # # # # # # # # # print("index", index)
# # # # # # # # # # # # # # this code is not working 

# # # # # # # # # # # # FIND THE SECOND GREATEST ELEMENT IN THE LIST 

# # # # # # # # # # # n = int(input("enter the number of elemets: "))

# # # # # # # # # # # numbers = []

# # # # # # # # # # # for i in range(n):
# # # # # # # # # # #     num = int(input())
# # # # # # # # # # #     numbers.append(num)

# # # # # # # # # # # if n < 2:
# # # # # # # # # # #     print("Need at least 2 elements!")
# # # # # # # # # # # else:
# # # # # # # # # # #     numbers.sort()
# # # # # # # # # # #     print("The second greatest element is =", numbers[-2])
# # # # # # # # # # # #this code is working properly 


# # # # # # # # # # #==========================================================================





# # # # # # # # # # #CHECk if a list is sorted in increasing order

# # # # # # # # # # n = int(input("Enter the numbers of element"))

# # # # # # # # # # numbers = []

# # # # # # # # # # for i in range(n):
# # # # # # # # # #     num = int(input())
# # # # # # # # # #     numbers.append(num)

# # # # # # # # # #     sorted_list = True

# # # # # # # # # #     for i in range(n-1):
# # # # # # # # # #         if numbers[i] > numbers[i + 1 ]:
# # # # # # # # # #             flag = False
# # # # # # # # # #             sorted_list = False

# # # # # # # # # #             break 
# # # # # # # # # #         if sorted_list:
# # # # # # # # # #             print("List is sorted ")
# # # # # # # # # #         else:
# # # # # # # # # #             print("List is sorted ")

    
# # # # # # # # # #COPY A LIST IN REVERSE ORDER 

# # # # # # # # # lst = list(map(int,input("enter numbers:").split()))
# # # # # # # # # #create a new list which will be in reversed

# # # # # # # # # reversed_list = lst[::-1] # this will be the slicing menthod 

# # # # # # # # # #print result 
# # # # # # # # # print("Reversed list:",reversed_list)

# # # # # # # # # #enter the input in spaces 

# # # # # # # # #linerar search 

# # # # # # # # lst = list(map(int,input("Enter the numbers:").split()))
# # # # # # # # target = int(input("enter the number to search:"))

# # # # # # # # # default index if not founnd 
# # # # # # # # index = -1

# # # # # # # # #loop throught the list 
# # # # # # # # for i in range(len((lst))):
# # # # # # # #     if lst[i] == target:
# # # # # # # #         index =  i # it will be used to store index
# # # # # # # #         break
# # # # # # # #     print("index",index)

# # # # # # # #=============================================================

# # # # # # # # Binary Search 

# # # # # # # lst = list(map(int,input("enter the sorted number:").split()))

# # # # # # # target = int(input("Enter number to search"))

# # # # # # # low = 0
# # # # # # # high = len(lst) -1
# # # # # # # index = -1

# # # # # # # while low <= high:
# # # # # # #     mid = (low + high) //2 # This will be the middle index 

# # # # # # #     if lst[mid] == target:
# # # # # # #         index = mid

# # # # # # #         break 
# # # # # # #     elif lst [mid] < target :
# # # # # # #         low = mid + 1 # search right 
# # # # # # #     else:
# # # # # # #         high = mid - 1 # search left 


# # # # # # #         print("index",index)

# # # # # # #======================================================================

# # # # # # #count sub arrays of the given sum 

# # # # # # lst = list (map(int,input("enter numbers:").split()))

# # # # # # target = int(input("Enter target sum:"))

# # # # # # count = 0

# # # # # # #check all the sub arrays 
# # # # # # for i in range(len(lst)):
# # # # # #     current_sum = 0

# # # # # #     for j in range (i,len(lst)):
# # # # # #         current_sum += lst[j]

# # # # # #         if current_sum == target :
# # # # # #             count += 1

# # # # # #             print ("Total subarrays:",count )

# # # # # #====================================================

# # # # # #PRInt each character 

# # # # # string = input("Enter a string:")

# # # # # #loop through each character

# # # # # for ch in string:
# # # # #     print(ch) 

# # # # #Reverse a string 

# # # # string = input("enter a string:")

# # # # #reverse using slicing 
# # # # reverse = string [::-1]

# # # # print("Reversed string",reverse)

# # # #Palindrome check

# # # String = input("Enter a string:")

# # # #reverse a string

# # # reverse =  String [::-1]

# # # #compare both the string 

# # # if String == reverse:
# # #     print("it is not a palindrome")
# # # else:
# # #     print("Not a palindrome ")


# # #====================================================

# # # cound the vovel and the consonents 
# # string = input ("enter a string").lower()

# # vowels = "aeiou"
# # v_count = 0
# # c_count = 0

# # for ch in string:
# #     if ch.isalpha():  # check the letter 
# #         v_count += 1
# #     else:
# #         c_count += 1

# #         print("vowels",v_count)
# #         print("consonents",c_count)

# #convert the stringg from upper case to lower case 

# String = input("enter a string:")

# result = ""

# for ch in String : 
#     if ch.islower():
#         result+= ch.upper() #convert to upper case 

#     elif ch.isupper():
#         result +=ch.lower() #convert to lower case 

#     else:
#         result += ch
#         print ("toggled string is :",result)