with open('Codingal.txt','w') as file:
    file.write("Hi! I am Penguin and I am 1 yr old.")
file.close()

with open('Codingal.txt','r') as file:
    data=file.readlines()
    print("Words in this file are....")
    for line in data:
        word=line.split()
        print(word)
file.close()

new_file=open('New_File.txt','x')
new_file.close()

import os
print("Checking if my_file exists or not....")
if os.path.exists("my_file.txt"):
    os.remove("my_file.txt")
else:
    print("the file does not exist")

my_file=open("my_file.txt","w")
my_file.write("Hi! I am Penguin and I am 1 yr old.")
my_file.close()

os.remove('Codingal.txt')

os.rmdir('L-3')

outputFile=open('UpdatedFile.txt','w')

inputFile=open('Repeated.txt','r')

lines_seen_so_far=set()
print("Eliminating duplicate lines....")

for line in inputFile:

    if line not in lines_seen_so_far:
        outputFile.write(line)

        lines_seen_so_far.add(line)
inputFile.close()
outputFile.close()