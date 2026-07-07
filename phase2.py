# # #count the string   with a given pref

# # def count_by_prefix(string , prefix):
# #     count = 0
# #     for s in string:
# #         if s.startswith(prefix):
# #             count += 1
# #             return count
        
# #         data = ["apple","bat","orange","banana"]
# #         pref = input("enter a prefix to search:")
# #         print(f"count:{count_by_prefix(data,pref)},{count}")

# #=================================================================

# #Capatilize the first letter of each word 

# sentence = input("Enter a sentence:")

# words = sentence.split()
# result = []

# for word in words:
#     #capatilize the first letter and keep others same
#     result.append(word.capitalize())

#     print ("".join(result))

#==================================================================
#capatilize first and last letter of each word 

sentence = input("enter a sentence:")
words = sentence.split()
result = []

for word in words:
    if len(word) > 1:
        new_word = word[0].upper() + word[1:-1] + word[-1].upper()
        result.append(new_word)

    else:
        result.append(word.upper())

        print("".join(result))
