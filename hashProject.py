#I Jatinder Pal Singh, 000917009, state that this is solely my work and no other student has helped me or did my work
#Project: File Hasher
#This script creates a hash value for a given file and then compares if the file has been changed or not.
#Also, before each line of code, I will add comments to explain what the code is doing.
#To write the code with better syntax, I have taken the references from the websites which have been mentioned before that line of code and have also used Claude AI for its better understanding.

#It lets the script to read arguments from the command line
import argparse
#It creates the hash value
import hashlib
#Assists with the file paths
import os

#Creating variable to save the hashes
HASHES_FILE = "hashes.txt"

#creating a funciton which will create hash value of a file, this will open the file to read in binary ('r' 'b'), will read everything in file, then hash the data and give it back in text.
# Reference: https://docs.python.org/3/library/hashlib.html#hashlib.new
def create_hash(path, algorithm):

#Reference: https://data-flair.training/blogs/file-handling-in-python/ and Course notes Input/Output
    with open(path, "rb") as file:
        data = file.read()
    return hashlib.new(algorithm, data).hexdigest()

#creating a function which will add one line to hash file, this will open the file in append mode ('a') and write the algorithm, hash value and path to the file.

def save_hash(path, algorithm, hash_value):
#Reference: https://docs.python.org/3/tutorial/inputoutput.html#methods-of-file-objects and Course notes - Input/ Output
    with open(HASHES_FILE, "a", encoding="utf-8") as file:
        file.write(algorithm + " " + hash_value + " " + path + "\n")

#creating a function which will look for the saved hash of a file, this will open the file in read mode ('r') and go through each line to find the matching algorithm and path, if found it will return the hash value, if not it will return an empty string.

def find_hash(path, algorithm):
    saved_hash = ""
    if os.path.exists(HASHES_FILE):
        with open(HASHES_FILE, "r", encoding="utf-8") as file:
            for line in file: 
#Reference: https://docs.python.org/3/library/stdtypes.html#str.split
                parts = line.strip().split(" ", 2)  
                if len(parts) == 3 and parts[0] == algorithm and parts[2] == path:
                    saved_hash = parts[1]
    return saved_hash


#Creating the parser to read command line arguments. The file argument is required as this will be the file to make its hash, the algorithm argument has value of sha256 and the action argument has value which will be returned.

#Reference: https://docs.python.org/3/library/argparse.html and Course notes - Arguments
parser = argparse.ArgumentParser(description="Create and compare file hash values")

parser.add_argument("-file", 
                    required=True,
                    help="path of the file to hash")

parser.add_argument("-algorithm",
                    choices=sorted(hashlib.algorithms_available),
                    default="sha256",
                    help="hashing algorithm (default: sha256)")

parser.add_argument("-action",
                    choices=["print", "save", "both", "compare"],
                    default="print",
                    help="print the hash, save it, do both, or compare it to the saved hash (default: print)")

# Read the command line arguments and get the full path of the file
args = parser.parse_args()
#Reference: https://docs.python.org/3/library/os.path.html#os.path.abspath
path = os.path.abspath(args.file)

# Try to create the hash, print, save,compare and watch for errors
#Reference: https://data-flair.training/blogs/python-exception/ and Course Notes - Error Handling
try:
#Calling the function to hash the file
    hash_value = create_hash(path, args.algorithm) 
#If the user choose print or both
    if args.action == "print" or args.action == "both":  
 #Print the hash on the screen        
        print(args.algorithm, "hash:", hash_value) 

#If the user choose save or both?
    if args.action == "save" or args.action == "both": 
#Calling the function to save the hash         
        save_hash(path, args.algorithm, hash_value)
#Showing the user it was saved and where it was saved        
        print("Hash saved to", HASHES_FILE) 

#If the user choose compare?
    if args.action == "compare":  

#Looking for the saved hash
        saved_hash = find_hash(path, args.algorithm)  

#If there is nothing found in the hash file, tell the user to get the hash first
        if saved_hash == "":  
#Tell the user there is no saved hash for this file and to use the save action first
            print("No saved", args.algorithm, "hash for this file. Use -action save first.")

#If both hashes are same, tell the user the file is the same            
        elif saved_hash == hash_value:
            print("MATCH: The file has not changed.")

#If both hashes are different, tell the user the file was changed
        else:  # The hashes are different
            print("NO MATCH: The file has changed!")  # The file was changed

#Now using except to catch any errors.

#If the file is not found, tell the user to check the path and try again
except FileNotFoundError:
    print("Error: File not found. Check the path and try again.")

#If the user does not have the permission to access it, print permission denied
except PermissionError:  # Runs if Windows or Linux blocks access
    print("Error: Permission denied")

#If the algorithm is not supported, tell the user to try sha256
except (ValueError, TypeError):
    print("Error: This algorithm does not work here. Try sha256.")

#If any other file problem occurs, print the error message
except OSError as error:
    print("Error:", error)