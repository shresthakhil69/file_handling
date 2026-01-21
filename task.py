# Question No 1
# You are developing a file analysis tool for a content summarizer app. The tool reads a
# large text file where each line is a sentence. The app wants to extract just the first word
# of each line for quick indexing and preview generation. Write a Python program that:
#  Defines a function named extract_firstwords(‘sample.txt’)
#  Reads the contents of the specified text file line by line
#  Extracts only the first word from each line
#  Returns a list of these first words
#  Prints the result to the screen
#  You may assume the file exists and contains multiple lines.
def extract_firstwords(file):
    with open(file,'r') as f:
            first_word=[]
            for line in f:
                word=line.split()
                first_word.append(word[0])
            print(first_word)

extract_firstwords('sample.txt')

# Question No 2
# In data management, it is often necessary to create backups or exact duplicates of text
# files. Python's with statement allows us to handle multiple file streams simultaneously,
# ensuring that data is read from a source and safely written to a destination. Write a
# Python program that copies the entire contents of an existing text file into a new file.
# 1. File Access:
# Open a source file named a.txt in read mode.
# Open a destination file named b.txt in write mode.
# 2. Efficient Processing:
# Instead of loading the whole file into memory at once, use a loop to read
# the source file line by line.
# 3. Data Transfer:
# Write each line retrieved from the source file directly into the destination
# file.
# 4. Resource Management:
# Use a Context Manager (with statement) to ensure both files are closed
# automatically, even if the program encounters an error during the copy
# process.

with open("sample.txt","r") as f, open("copysample.txt",'w') as f1:
     for i in f:
          f1.write(i)
     

# Question No 3
# Develop a script that analyzes a text file called story.txt and reports the number of
# words found on every individual line.
#  Use a context manager (with statement) to open story.txt in read mode.
#  Initialize a variable to keep track of the current line number, starting at 1.
#  Iterate through the file line by line.
#  For each line, use the .split() method to break the text into a list of words.
#  Calculate the length of that list to find the word count.
# For every line in the file, print a formatted message showing the line number and
# its corresponding word count example Line 1: 5 words

with open("story.txt",'r')as f:
     i = 0
     for s in f:
        i+=1
        count_word = s.split()
        print(f"Line {i}-",len(count_word),"words")





# Question No 4
# Write a program that counts how many lines exist in a specific file. Requirements:
#  Open story.txt in read mode.
#  Use a counter variable to keep track of the lines.
#  Print the total count at the end.
count = 0

with open("story.txt", 'r') as f:
    for line in f:
        count += 1

print("Total number of lines:", count)


# Question No 5
# Write a program that reads employees.txt and only copies lines containing the word
# ‘Python into a new file called management.txt. Requirements:
#  Open both files simultaneously using with statement.
#  Use if condition inside the loop to check for the keyword.

with open("employees.txt","r") as f,open("management.txt",'w') as f1:
     for i in f:
         line = i.split()
         for j in line:
              if j=="python":
                   f1.write(i)

# Question No 6
# Read a file numbers.txt containing one number per line, calculate the square of each
# number, and write the results to squared.txt. Requirements:
#  Remember to convert the string data from the file into an int() before calculating.
#  Convert the result back to a str() before writing, as files only accept strings.

with open("numbers.txt",'r') as f, open("squared.txt","w")as f1:
     for i in f:
          i = int(i)
          sq = i**2
          sq = str(sq)
          f1.write(f'{sq}\n')

# Question No 7
# Create a program that asks the user to type a message and adds that message to the end
# of history.log without deleting what is already there. Requirements:
#  Use the append mode ('a') instead of write mode.
#  Ensure each new entry starts on a new line by adding \n.

with open("history.txt","a") as f:
     user = input("Enter message: ")
     f.write(f'{user}\n')

# Question No 8
# Write a program that reads input.txt and writes a version of it to output.txt where every
# single letter is capitalized. Requirements:
#  Use the .upper() string method on each line.
#  Ensure the formatting (line breaks) remains the same
with open ("input.txt",'r') as ff, open("output.txt",'w')as FF:
     for i in ff:
          FF.write(i.upper())