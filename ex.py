'''
1. Programming basics
Write a function in your best language that checks whether a string is a palindrome. Example: "madam" → true, "hello" → false. Explain the time complexity.
'''

from numpy import array


s = input()
S = s[::-1]
print(S)

if  s == S:
    print("Pelindrome")
else:
    print("Not Pelindrome")


'''
2. Data structures
What is the difference between an array and a linked list? Give one situation where a linked list is better.
'''
"array is a collection of elements stored in memory, we can access it by index and we can store multiple arrays in same varialble, liked list is data structure where data is stored in saprete objects called nodes."



'''
3. SQL/DBMS
Write an SQL query to find the second highest salary from an employees table. Also explain the difference between a primary key and a foreign key.
select * from employees where salaraty = (select distinct salary from employees order by salary desc limit 1 offset 1);
primary key is a unique identifire for record tabel, foreign key astablish connection beween two tables

4. OS basics
What is the difference between a process and a thread? Name two conditions required for a deadlock.


5. Networking
What happens, step by step, when you type google.com in a browser and press Enter? Keep it brief. Also: what is the difference between TCP and UDP?
when we we type google.com in brower then it generates http request and send it to dns server to get ip address of google and then it sends req to google server and  then google server send back the response to our browser and then browsert renders the page.

6. Web basics (skip only if you have never done web)
Explain the difference between let, var, and const in JavaScript. What is an API? What does fetch() do?
idk javascript, api is a set of rules and protocols for buildding and interacting with software applications, fetch() is used to make network requests to retrive resorses from a server..

7. Debugging
Find the bug in this pseudo-code:

text
for i = 0 to length(array):
    print(array[i])
Explain what goes wrong and how to fix it.
array is not defines and for loop syntax is wrong
to fix this  we can 

for i in range(0, len(array)):
    print(array[i])


8. Git/version control
What is a Git commit? What is a branch? What do you do if two people change the same file and Git shows a merge conflict?
git commit is a commad to send a updated code to git repo with comments, and if two ppl changes same file and the git shows a merge conflict then we can compare the comitts and selcet code we need and we can descard unessesory code if we want to and that only a admin of the repo can do it .

9. Your project
Describe one project you have built—college, personal, or diploma. What tech did you use? What was your role? What was one problem you faced and how did you solve it?
i made a django project that have a blog and a forum where user can post their blogs and other user can comment on it, i used django, python, html, css, js for this project and my role was to make the backend of the project and one problem i faced was to make the comment section work properly and i solved it by using ajax to make the comment section work without refreshing the page.

10. Logic/aptitude
You have an array of numbers where every number appears twice except one number, which appears once. How would you find the single number? Explain your approach.
ARRAY = [4, 1, 2, 1, 2]
for i in ARRAY:
    if ARRAY.count(i) == 1:
        print(i)
        break
'''

