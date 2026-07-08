# # # # # # # #count the string   with a given pref

# # # # # # # def count_by_prefix(string , prefix):
# # # # # # #     count = 0
# # # # # # #     for s in string:
# # # # # # #         if s.startswith(prefix):
# # # # # # #             count += 1
# # # # # # #             return count
        
# # # # # # #         data = ["apple","bat","orange","banana"]
# # # # # # #         pref = input("enter a prefix to search:")
# # # # # # #         print(f"count:{count_by_prefix(data,pref)},{count}")

# # # # # # #=================================================================

# # # # # # #Capatilize the first letter of each word 

# # # # # # sentence = input("Enter a sentence:")

# # # # # # words = sentence.split()
# # # # # # result = []

# # # # # # for word in words:
# # # # # #     #capatilize the first letter and keep others same
# # # # # #     result.append(word.capitalize())

# # # # # #     print ("".join(result))

# # # # # #==================================================================
# # # # # #capatilize first and last letter of each word 

# # # # # sentence = input("enter a sentence:")
# # # # # words = sentence.split()
# # # # # result = []

# # # # # for word in words:
# # # # #     if len(word) > 1:
# # # # #         new_word = word[0].upper() + word[1:-1] + word[-1].upper()
# # # # #         result.append(new_word)

# # # # # else:
# # # # #         result.append(word.upper())

# # # # #         print("".join(result))


# # # # # the above code is not working properly

# # # # # frequency of each character using a dictionary
# # # # # a dictionary stores characters as keys 

# # # # text = input("enter a string:")
# # # # freq={}

# # # # for char in text:
# # # #     if char in freq:
# # # #         freq[char] += 1 
# # # #     else:
# # # #         freq[char] = 1
# # # #         print(freq)
# # # #------------------------------------------

# # # #check if two strings are anagrams = if they contain eact same character and exact same frequency 

# # # A1 = input("string 1:").lower
# # # A2 = input("string 2:").lower
    
# # # if sorted(A1) == sorted(A2):
# # #      print("they are anagram")

# # # else:
# # #     print("not anagrams")

# # ###THIS CODE IS NOT WORKING 

# # #sort words in a sentence alphabetically 

# # sentence = input("Enter a sentence:")

# # words = sentence.split()

# # words.sort()

# # print("".join(words))


# #print unique elements in the list using the set 

# items = [1,2,3,4,5,6,7]

# unique_items = set (items)
# print(list(unique_items))

