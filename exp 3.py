sentence = input("ENTER THE SENTENCE: ") 
# Gets a sentence from the user and stores it in the variable 'sentence' 
words = sentence.split() 
# Splits the sentence into individual words based on space. 
# Example: "Python is easy" → ['Python', 'is', 'easy'] 
 
counts = dict() 
# Creates an empty dictionary to store each word and its occurrence count 
 
for word in words: 
    # Takes each word from the 'words' list one by one 
 
    if word in counts: 
        # Checks whether the word is already present in the dictionary 
 
        counts[word] += 1 
        # If the word already exists, increases its count by 1 
 
    else: 
        # Executes when the word is not already present in the dictionary 
 
        counts[word] = 1 
        # Adds the new word to the dictionary with a count of 1 
 
print(counts) 
# Displays the dictionary containing each word and its number of occurrences
