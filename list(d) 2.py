word = input("Enter the word:")  
print("Ordinal Values of ",word,"are:")  
for x in dict.fromkeys(word):  
 print(x," : ",ord(x))
