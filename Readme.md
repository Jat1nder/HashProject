**#File Hasher**



This python script will create the hash value for a file, save it and then compare it if there are any changes. 





**#Requirements**



1\. Python 3

2\. The modules used are argparse, hashlib and os which are built in.



**#How to Run**



1\. Download hashProject.py.

2\. Open a terminal in the folder where you saved it.

3\. Run one of the commands below. On Linux or macOS, use python3 instead of py.



**Command**                                                                What it does 



py hashProject.py -file test.txt                                      Prints the hash

py hashProject.py -file test.txt -action save                        Saves the hash to hashes.txt 

py hashProject.py -file test.txt -action both                        Prints and saves the hash 

py hashProject.py -file test.txt -action compare                     Compares the file to its saved hash 

py hashProject.py -h                                                 Shows the help and all the algorithms 



**#Arguments**



Argument            Required                 Description



file                  Yes                  Path of the file.

algorithm             No                 Hashing algorithm

action                No               print, save, both, or compare.





**#Reflection**



This was my first python project and I found it both challenging and fun, the toughest part was finding the saved hash in hahes.txt file, each line had three parameter in that function which are the algorithm, the hash and the path to the file, I needed to understand how split function cuts the line into three parts, for that I took the documentative reference of it from the website and also used Claude (AI) for better understanding of it as it provided me with a lot of example which help me understood the split function properly. For example, in code, split(" ", 2) cuts the line into three parts, the 2 here means that it only splits the first two spaces so that a path like mine which has a folder name of "DRIVE K", does not break and gives a path error and understanding it properly I felt great. Overall, this project helped me with better understanding of functions, loops and gave me a great experience on how to work with files.

