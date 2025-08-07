# for number in range(1, 11):
#     print(number)

# ####
# word = "Python"
# print("Number of letters:", len(word))


# #######
# ##word = input("Enter your name: ")
# word_set = f"Your name has {len(word)} letters."
# print(word_set)

# ####
# def greet(name):
#     print("Hello", name)

# greet("Wycliff")  # Call the function



# #############
# def greet(word):
#     print("Input:", len(word))     # Number of letters
#     print("Output:", set(word))   # No duplicates

# greet("cba")



def greet(word):
 
    unique_letters = "".join(sorted(set(word)))
    print("Input:", unique_letters)
    
    print("Output:", len(unique_letters))
greet("bbbbb")


