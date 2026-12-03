string = input("Enter a word: ") 
first = string[0] 
mod_str = first+string[1:].replace(first,'$') 
print("Modified string: ",mod_str)
