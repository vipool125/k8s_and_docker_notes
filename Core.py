'''input:
a = ['apple','apex','appolo']
output: "ap
diagonal
palindrome             extrapreneur

str1='a=2 ,b=23,name=prakash'
dict1=dict(map(lambda x:x.split('='),str1.split(',')))
print("dict will be :",dict1)
# Python 3.x code to demonstrate star pattern



from flask import Flask
from flask import make_response
app = Flask(__name__)
@app.route('/')
def home():
    return "Hello World!"
@app.route('/<page_name>')
def other_page(page_name):
    response = make_response('The page named %s does not exist.' \
                             % page_name, 404)
    return response
if __name__ == '__main__':
    app.run(debug=True)

'''




# Function to demonstrate printing pattern
def pypart(n):
    # outer loop to handle number of rows
    # n in this case
    for i in range(0, n):

        # inner loop to handle number of columns
        # values changing acc. to outer loop
        for j in range(0, i + 1):
            # printing stars
            print("* ", end="")

        # ending line after each row
        print("\r")


# Driver Code
n = 5
pypart(n)




# Python 3.x code to demonstrate star pattern

# Function to demonstrate printing pattern triangle
def triangle(n):
    # number of spaces
    k = n - 1

    # outer loop to handle number of rows
    for i in range(0, n):

        # inner loop to handle number spaces
        # values changing acc. to requirement
        for j in range(0, k):
            print(end=" ")

        # decrementing k after each loop
        k = k - 1

        # inner loop to handle number of columns
        # values changing acc. to outer loop
        for j in range(0, i + 1):
            # printing stars
            print("* ", end="")

        # ending line after each row
        print("\r")


# Driver Code
n = 5
triangle(n)


# Python 3 program to print
# diagonal star patterns

def pattern(n):
    # Loop denoting rows
    for i in range(0, n):

        # Loop denoting columns
        for j in range(0, n):

            # Checking boundary conditions and main
            # diagonal and secondary diagonal conditions
            if (i == 0 or j == 0 or i == j
                    or i == n - 1 or j == n - 1
                    or i + j == n - 1):
                print("*", end="")
            else:
                print(" ", end="")

        print("")


# Driver code
# n denotes size which should be odd
n = 7

# Function calling
pattern(n)

# This code is contributed by Nikita Tiwari.









s = "i like this program very much"
I= s.split(' ')
string =[]
for i in I:
	string.insert(0, i)

print("Reversed String:")
print(" ".join(string))















# Python program to demonstrate single inheritance
# Base class
class Parent:
	def func1(self):
		print("This function is in parent class.")


# Derived class
class Child(Parent):
	def func2(self):
		print("This function is in child class.")

# Driver's code
object = Child()
object.func1()
object.func2()




# Multiple Inheritance using two classes:
class Father():
    def Driving(self):
        print("Father Enjoys Driving")
class Mother():
    def Cooking(self):
        print("Mother Enjoys Cooking")
class Child(Father, Mother):
    def Playing(self):
        print("Child Loves Playing")
c = Child()
c.Driving()
c.Cooking()
c.Playing()






#multilevel inheritance
class Father():
    def showF(self):
        print("father method is called")

class Son(Father):
    def showS(self):
        print("Son  method is called")

class Grandson(Son):
    def showG(self):
        print("Grandson method is called")
g=Grandson()
g.showG()  #by using this object you can access the alll methods
g.showF()
g.showF()



class Father():
    def __init__(self):
        print("f c")
    def showF(self):
        print("father method is called")

class Son(Father):
    def __init__(self):
        super().__init__()
        def __init__(self):
            print("s c")
    def showS(self):
        print("Son  method is called")

class Grandson(Son):
    def __init__(self):
        super().__init__()     #calling son class constructer
        def __init__(self):
            print("Gc c")
    def showG(self):
        print("Grandson method is called")
g=Grandson()

#exception handling
# Program to handle multiple errors with one
# except statement
# Python 3

def fun(a):
    if a < 4:
        # throws ZeroDivisionError for a = 3
        b = a / (a - 3)

    # throws NameError if a >= 4
    print("Value of b = ", b)


try:
    fun(3)
    fun(5)

# note that braces () are necessary here for
# multiple exceptions
except ZeroDivisionError:
    print("ZeroDivisionError Occurred and Handled")
except NameError:
    print("NameError Occurred and Handled")

finally:
    # this block is always executed
    # regardless of exception generation.
    print('This is always executed')







#############################################################


nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
res=list(filter(lambda x:x%3==0,nums))
print(res)

l2=[n for n in range(10) if n%2==0 if n%3==0]
print(l2)




nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_nums = list(filter(lambda x: x%2 == 0, nums))
print(even_nums)



s = "vipul yashwant deshmukh"
res1=' '.join(map(lambda s :s[:-1]+ s[-1].upper(),s.title().split()))
print(res1)




# Function to find a pair with the given difference in the list.
# This method handles duplicates in the list
def findPair(A, diff):
    # sort list in ascending order
    A.sort()
    s = set()  # take an empty set
    i = 0     # do for every element in the list
    while i < len(A):

        while i + 1 < len(A) and A[i] == A[i + 1]:         # to avoid printing duplicates (skip adjacent duplicates)
            i = i + 1

        if A[i] - diff in s:         # check if pair with the given difference `(A[i], A[i]-diff)` exists
            print((A[i], A[i] - diff))

        if A[i] + diff in s:      # check if pair with the given difference `(A[i]+diff, A[i])` exists
            print((A[i] + diff, A[i]))

        s.add(A[i])  # insert the current element into the set

        i = i + 1

if __name__ == '__main__':
    A = [1, 5, 2, 2, 2, 5, 5, 4,2,5,3,7,1,8,4]
    diff = 3

    findPair(A, diff)


# Python3 implementation of simple method
# to find count of pairs with given sum.

def Count(arr, n, sum): #kpmg,project,status code difrence betwee

    count = 0  # Initialize result

    # Consider all possible pairs
    # and check their sums
    for i in range(0, n):
        for j in range(i + 1, n):
            if arr[i] + arr[j] == sum:
                count += 1

    return count


# Driver function
arr = [1, 5, 7, -1, 5]
n = len(arr)
sum = 6
print("Count of pairs is", Count(arr, n, sum))




string = "Great responsibility fuyyjb";
#print("Duplicate characters in a given string: ");
#Counts each character present in the string
for i in range(0, len(string)):
    count = 1;
    for j in range(i+1, len(string)):
        if(string[i] == string[j] and string[i] != ' '):
            count = count + 1;
            #Set string[j] to 0 to avoid printing visited character
            string = string[:j] + '0' + string[j+1:];

    #A character is considered as duplicate if count is greater than 1
    if(count > 1 and string[i] != '0'):
        print(string[i]);


# Python3 program
#Remove all duplicates words from a given sentence          /////////////Imp
string = 'Python is great and Java is also great'
print(' '.join(dict.fromkeys(string.split())))










tuple = (4,5, [1,2,3], 8,6)
tuple[2][0] =100
print(tuple)
# Python program to capitalize /////////////////////////////////////////////////Imp
# first and last character of each word of a String Function to do the same
#The title() function which is used to convert the first character in each word to Uppercase
# and remaining characters to Lowercase in the string and returns a new string.
s = "vipul yashwant deshmukh"
res=' '.join(map(lambda s: s[:-1] + s[-1].upper(),s.title().split()))
print(res)



def decor(num):
    def inner():
        a =num()
        add=a+5
        return add
    return inner

@decor
def num():
    return 15
print(num())



def multiply_by(num):
    def _multiply(method):
        def _multiply_method(a, b):
            return method(a, b) * num

        return _multiply_method

    return _multiply


@multiply_by(3)
def add(a, b):
    return a + b
print(add(1, 5))



#generator
def simple():
    for i in range(10):
        if(i%2==0):
            yield i

for i in simple():
    print(i)



my_list=[12,13,13,15,17,17]
new_list=[]
while my_list:
    min=my_list[0]
    for i in my_list:
        if i>min:
            min=i
    new_list.append(min)
    my_list.remove(min)
print(new_list)









my_list=[12,13,13,15,17,17,16,18]
new_list=[n for n in my_list if i%3==0]
print(new_list)


a=[12,131,1,22,33145,123,88]
new_list=[n for n in a if n%2==0 or n%2==4]
print(new_list)





s= 'aaaaabbbbbb'
l=[]
for i in s:
	if i not in l:
		l.append(i)
		output=''.join(l)
print(output)

arr = [1, 2, 3, 4, 2, 7, 8, 8, 3];   
   
print("Duplicate elements in given array: ");  
#Searches for duplicate element  
for i in range(0, len(arr)):  
    for j in range(i+1, len(arr)):  
        if(arr[i] == arr[j]): 
            print(arr[j])

MyList = ["b", "a", "a", "c", "b", "a", "c",'a']
new_dict={}
for i in MyList:
	new_dict[i]=MyList.count(i)
print(new_dict)




a = [2,1,23,45,55,34,45]
mylist = [num for num in a if num%3==0 or num%5==0]
print(mylist)
list=[n for n in range(10) if n%3==0]
print(list)

MyList = ["b", "a", "a", "c", "b", "a", "c",'a']
duplicate_dict = {i:MyList.count(i) for i in MyList}
print(duplicate_dict)

# Python code to demonstrate
# method to remove i'th character
# using join() + list comprehension

# Initializing String
test_str = "GeeksForGeeks"

# Removing char at pos 3
# using join() + list comprehension
new_str = ''.join([test_str[i] for i in range(len(test_str)) if i != 2])

# Printing string after removal
# removes ele. at 3rd index
print (new_str)



# initializing list
test_list = [1, 4, 4, 4, 5, 6, 7, 4, 3, 3, 9]

# printing original list
print ("The original list is : " + str(test_list))
# Python3 code to demonstrate
# removing consecutive duplicates
# using zip_longest()+ list comprehension
from itertools import zip_longest

# initializing list
test_list = [1, 4, 4, 4, 5, 6, 7, 4, 3, 3, 9]

# printing original list
print ("The original list is : " + str(test_list))

# using zip_longest()+ list comprehension
# removing consecutive duplicates
res = [i for i, j in zip_longest(test_list, test_list[1:])if i != j]

# printing result
print ("List after removing consecutive duplicates : " + str(res))

'''

from collections import Counter

# initializing string
test_str = "GeeksforGeeks"
chr_list =['f','g','t','a']
res = {key: val for key, val in dict(Counter("".join(test_str))).items() if key in chr_list}
res = Counter(test_str)
print(res)


# Python 3 code to demonstrate Maximum frequency character in String collections.Counter() + max()


# Python code to count and display number of vowels
# Simply using for and comparing it with a
# string containing all vowels
string = "Geeks for Geeks"
vowels = "AaEeIiOoUu"

final = [element for element in string if element in vowels]
print(len(final))
print(final)



# Python3 code to demonstrate
# removal of bad_chars
# using filter()
# initializing bad_chars_list
bad_chars = [';', ':', '!', "*"]
# initializing test string
test_string = "Ge;ek*s:fo!r;Ge*e*k:s!"

# using filter() to remove bad_chars  #
# The 'not' is a Logical operator in Python that will return True if the expression is False
test_string = ''.join((filter(lambda i: i not in bad_chars, test_string)))
# printing resultant string
print("Resultant list is : " + str(test_string))




# Python code to count number of unique matching  characters in a pair of strings
# count function count the common unique  characters present in both strings .
str1 = 'aabcddekll12@'  # first string
str2 = 'bb221a1@55k'  # second string
def count(str1, str2):
	# set of characters of string1
	set_string1 = set(str1)

	# set of characters of string2
	set_string2 = set(str2)

	# using (&) intersection mathematical operation on sets
	# the unique characters present in both the strings
	# are stored in matched_characters set variable
	matched_characters = set_string1 & set_string2

	# printing the length of matched_characters set
	# gives the no. of matched characters
	print("No. of matching characters are : " + str(len(matched_characters)))



txt = "     banana     "
x = txt.lstrip()
print("of all fruits", x, "is my favorite")


txt = "apple, banana, cherry"
# setting the maxsplit parameter to 1, will return a list with 2 elements!
x = txt.rsplit(", ", 1)
print(x)


thistuple = (1, 3, 7, 8, 7, 5, 4, 6, 8, 5)
x = thistuple.count(5)
print(x)


# initializing string
test_str = "GeeksforGeeks"
# using collections.Counter() + max() to get Maximum frequency character in String
res = Counter(test_str)
res = max(res, key = res.get)
print(res)

txt = ",,,,,ssaaww.....banana"
x = txt.lstrip(",.asw")
print(x)




txt = "apple#banana#cherry#orange"
# setting the maxsplit parameter to 1, will return a list with 2 elements!
x = txt.split("#", 1)
print(x)


#Split a string into a list, using comma, followed by a space (, ) as the separator:
txt = "apple, banana, cherry"
x = txt.rsplit(", ")
print(x)

# Python program to demonstrate the use of
# swapcase() method

string = "gEEksFORgeeks"

# prints after swappong all cases
print(string.swapcase())

string = "striver"
print(string.swapcase())


#List Comprehension vs map.
#map:Return an iterator that applies a function to every item of iterable,
#yielding the results.
#Using map() function
#l1=map(lambda x:x*x,range(1,11))
#print (l1)#Output:<map object at 0x00C0EC10>
#print (list(l1))#Output:[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

#Using List Comprehension
l2=[x*x for x in range(1,11)]
print (l2)#Output:[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]


 #Nested loops in List Comprehension.
#List comprehension can contain one or more for clause.
#Example 1: Flatten a list using List Comprehension with two ‘for’ clause:

l1=[[1,2,3],[4,5,6],[7,8,9]]
l2=[num2 for num1 in l1 for num2 in num1]
print (l2) #Output:[1, 2, 3, 4, 5, 6, 7, 8, 9]


#Multiple if condition in List Comprehension.
#List comprehension can contain zero or more if clause.
#Example: Finding numbers that are divisible by 2 and 3.
l1=[1,2,3,4,5,6,7,8,9,10,11,12]
l2=[n for n in l1 if n%2==0 if n%3==0]
print (l2)#Output:[6, 12]

#The expression can be tuple in List Comprehension.
#We can mention expression as a tuple in a list comprehension.
l1=[[n for n in range(10) if n %2==0] for n1 in range(3)]
print (l1)


#Set Comprehensions:
#Like List comprehension, Python supports Set Comprehension also.
#Set comprehension is written within curly braces{}.Returns new set based on existing iterables.
#{expression for item in iterable if conditional}

s1={n for n in range(1,11) if n%2==0}
print (s1)  #even nos.

s1={n*n for n in range(1,11)}
#Sets are unordered.
print (s1) #Output: {64, 1, 4, 36, 100, 9, 16, 49, 81, 25}

s={(n,n*n) for n in range(1,11) if n%2==0}
print (s)#Output:{(6, 36), (4, 16), (10, 100), (2, 4), (8, 64)}
evenno=[n for n in range(1,11) if n%2==0]
print (evenno) #Output:[2, 4, 6, 8, 10] list comp..




#Sets are unordered
print (s)#Output:{(6, 36), (4, 16), (10, 100), (2, 4), (8, 64)}
print (type(s))   #if condition



# How would you produce a list with unique elements from a list with duplicate elements?
duplicates = ['a','b','c','d','d','d','e','a','b','f','g','g','h']
uniqueItems = (set(duplicates))
print(uniqueItems)


# List comprehension vs filter.
#filter:Returns an iterator from those elements of iterable for which function returns true.
#iterable may be either a sequence, a container which supports iteration, or an iterator

#Using filter function
#evennumber=filter(lambda x: x%2==0,range(1,11))
#filter() returns an iterator.
#print (evennumber) #Output:<filter object at 0x0144EC10>
#print (list(evennumber))#Output:[2, 4, 6, 8, 10]


#Using List Comprehension
evenno=[n for n in range(1,11) if n%2==0]
print (evenno) #Output:[2, 4, 6, 8, 10]


List=[22,13,14,15,45,46,78]
new_even=[n for n in List if n%2==0 if n%3==0]
print(new_even)


# Python program to print Even Numbers in a List

# list of numbers
#list1 = [10, 21, 4, 45, 66, 93, 11]


# we can also print even no's using lambda exp.
#even_nos = list(filter(lambda x: (x % 2 == 0), list1))

#print("Even numbers in the list: ", even_nos)






vip="Lorem ipsum dolor sit amet, consectetur adipiscing elit," \
    " sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, " \
    "quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. " \
    "Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur." \
    " Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum."
l=[]
for i in vip:
    if i not in l:
        l.append(i)
        output=" ".join(l)
print(output)










'''
def count_upper_case_letters(str_obj):
    count = 0
    for elem in str_obj:
        if elem.isupper():
            count += 1
    return count
count = count_upper_case_letters('This Is a Sample Text')
print(count)

# Python3 program to print
# all repeating elements
from collections import Counter


def printRepeating(arr, n):
    # Counting frequencies
    freq = Counter(arr)

    # Traverse the freq dictionary and
    # print all the keys whose value
    # is greater than 1
    for i in freq:
        if (freq[i] > 1):
            print(i, end=" ")


# Driver code
arr = [12, 10, 9, 45, 2, 10, 10, 45]
n = len(arr)
printRepeating(arr, n)



a_string = "a,b,c"
letter_list = a_string.split(",")
print(letter_list)


# Python3 code to demonstrate
# list slicing from K to end
# using None

# initializing list
test_list = [5, 6, 2, 3, 9]

# printing original list
print ("The original list is : " + str(test_list))

# index to begin slicing
K = 2

# using None
# to perform list slicing from K to end
res = test_list[K : None]

# printing result
print ("The sliced list is : " + str(res))



# Python3 code to demonstrate
# conversion of lists to dictionary
# using naive method

# initializing lists
test_keys = ["Rash", "Kil", "Varsha"]
test_values = [1, 4, 5]

# Printing original keys-value lists
print ("Original key list is : " + str(test_keys))
print ("Original value list is : " + str(test_values))

# using naive method
# to convert lists to dictionary
res = {}
for key in test_keys:
	for value in test_values:
		res[key] = value
		test_values.remove(value)
		break

# Printing resultant dictionary
print ("Resultant dictionary is : " + str(res))

# Python 3 program to remove  matching duplicates
def removeChars(string1, string2):

	# we extract every character of string string 2
	for i in string2:

		# we find char exit or not
		while i in string1:

			itr = string1.find(i)
		# if char exit we simply remove that char
			string1 = string1.replace(i, '')

	return string1

# Driver Code
if __name__ == "__main__":

	string1 = "'Thinkbumblebee Analytics'"
	string2 = "mask"
	print(removeChars(string1, string2))

	# This code is contributed by ukasp.


# Python code to reverse a string
# using reversed()

# Function to reverse a string
def reverse(string):
	string = "".join(reversed(string))
	return string

s = "Geeksforgeeks"

print ("The original string is : ",end="")
print (s)

print ("The reversed string(using reversed) is : ",end="")
print (reverse(s))





from itertools import zip_longest
x =[1, 2, 3, 4, 5, 6, 7]
y =[8, 9, 10]
z = list(zip_longest(x, y))
print(z)

import itertools
for x in itertools.zip_longest(range(10),range(5)):
    print(x)






def checkString(str):
	# intializing flag variable
	flag_l = False
	flag_n = False

	# checking for letter and numbers in
	# given string
	for i in str:

		# if string has letter
		if i.isalpha():
			flag_l = True

		# if string has number
		if i.isdigit():
			flag_n = True

	# returning and of flag
	# for checking required condition
	return flag_l and flag_n


# driver code
print(checkString('thishasboth29'))
print(checkString('geeksforgeeks'))

# Python3 code to count vowel in
# a string using set  Function to count vowel
str = "GeeksforGeeks"
def vowel_count(str):
	# Initializing count variable to 0
	count = 0

	# Creating a set of vowels
	vowel = set("aeiouAEIOU")

	# Loop to traverse the alphabet
	# in the given string
	for alphabet in str:

		# If alphabet is present
		# in set vowel
		if alphabet in vowel:
			count = count + 1

	print("No. of vowels :", count)
# Function Call
vowel_count(str)



from functools import reduce
words=["mary","had","a","littale","lamb"]
biggest_word=reduce(lambda x,y:x if len(x)>len(y) else y,words)
print(biggest_word)
# Python3 program to find length
# of the longest prefix which
# is also suffix
def longestPrefixSuffix(s):
	n = len(s)

	for res in range(n // 2, 0, -1):

		# Check for shorter lengths
		# of first half.
		prefix = s[0: res]
		suffix = s[n - res: n]

		if (prefix == suffix):
			return res

	# if no prefix and suffix match
	# occurs
	return 0


# Driver Code
if __name__ == "__main__":
	s = "blablabla"
	print(longestPrefixSuffix(s))

# This code is contributed by Nikita Tiwari.







from itertools import chain

st1 = "Geeks"
st2 = "for"
st3 = "Geeks"

res = list(chain(st1, st2, st3))
print("before joining :", res)

ans = ''.join(res)
print("After joining :", ans)

#Input: 'one two three four five six seven'
#Output: 'one owt three ruof five xis seven'



s = "i like this program very much"
words = s.split(' ')
string =[]
for i in words:
	string.insert(0, i)

print("Reversed String:")
print(" ".join(string))






##Generator
##
def simple():
	for i in range(10):
		if (i % 2 == 0):
			yield i

	# Successive Function call using for loop
for i in simple():
	print(i)

list = [1, 2, 3, 4, 5, 6, 7]

# List Comprehension
z = [x ** 3 for x in list]
print(z)






#The strip() method removes any leading (spaces at the beginning) and
# trailing (spaces at the end) characters (space is the default leading character to remove)
vip = 'v rbvrfdgg  dfbfdb     dfd'
x = vip.strip()
print(x)

text = 'geeks for geeks'
word = 'geeks'
# Splits at space
print(text.split())


# Python3 code to demonstrate working of
# Remove multiple empty spaces from string List
# Using list comprehension + strip()

# initializing list
test_list = ['gfg', ' ', ' ', 'is', '		 ', 'best']

# Remove multiple empty spaces from string List
# Using list comprehension + strip()
res = [ele for ele in test_list if ele.strip()]
print(res)

# Python3 code to demonstrate working of
# remove additional space from string
# Using split() + join()

# initializing string
test_str = "GfG is good		 website"

# printing original string
print("The original string is : " + test_str)

# using split() + join()
# remove additional space from string
res = " ".join(test_str.split())
print(res)

res1 =" ".join(test_str.split())
print(res1)
'''# Python3 code to remove whitespace
#string = ' g e e k  s'
#def remove(string):
#	return "".join(string.split())
#print(remove(string))

# Python3 code to demonstrate
# splitting string to list of characters.
# using list slicing
# Python3 code to demonstrate
# splitting string to list of characters.
# using map() + lambda

# initializing string
#test_string = "GeeksforGeeks"

# using map() + lambda
# for splitting string to list of characters
#res = list(map(lambda i:i, test_string))
#print(res)

# Python3 program to Split string into characters
#word = 'geeks'
#def split(word):
#	return list(word)

#print(split(word))
# Python code to demonstrate
# conversion of list of ascii values
# to string

# Initialising list
#ini_list = [71, 101, 101, 107, 115, 102,111, 114, 71, 101, 101, 107, 115]

# Using Naive Method
#res = ""
#for val in ini_list:
#	res = res + chr(val)

# Printing resultant string
#print ("Resultant string", str(res))

# Python3 code to demonstrate working of
# Convert String list to ascii values
# using loop + ord()

# initialize list
test_list = ['gfg', 'is', 'best']

# Convert String list to ascii values
# using loop + ord()
res = []
for ele in test_list:
	res.extend(ord(num) for num in ele)

# printing result
print("The ascii list is : " + str(res))
'''
# Python program to demonstrate the use of
# count() method using optional parameters

# string in which occurrence will be checked
string = "geeks for geeks"

# counts the number of times substring occurs in
# the given string between index 0 and 5 and returns
# an integer
print(string.count("geeks", 0, 5))
print(string.count("for",))

word = 'CatBatSatFatOr'
# Splitting at t
print(word.split('t'))

txt = "The best things in life are free!"
print("free" in txt)

txt = "The best things in life are free!"
print("expensive" not in txt)

#slicing
b = "Hello, World!"
print(b[2:5])
b = "Hello, World!"
print(b[:5])

b = "Hello, World!"
print(b[-5:-2])

a = "Hello, World!"
print(a.upper())

a = "Hello, World!"
print(a.lower())


#replace
a = "Hello, World!"
print(a.replace("H", "J"))


#Split String The split() method returns a list where
# the text between the specified separator becomes the list items.
#The split() method splits the string into substrings if it finds instances of the separator:

a = "Hello, World!"
print(a.split(",")) # returns ['Hello', ' World!']

a = "Hello"
b = "World"
c = a + " " + b
print(c)


#The format() method takes the passed arguments, formats them, and
# places them in the string where the placeholders {} are:
age = 36
txt = "My name is John, and I am {}"
print(txt.format(age))

quantity = 4
itemno = 567
price = 49.95
myorder = "I want {} pieces of item {} for {} dollars."
print(myorder.format(quantity, itemno, price))



#Escape Character
#To insert characters that are illegal in a string, use an escape character.
#An escape character is a backslash \ followed by the character you want to insert.
#An example of an illegal character is a double quote inside a string that is surrounded by double quotes:

#Example
#You will get an error if you use double quotes inside a string that is surrounded by double quotes:

#txt = "We are the so-called "Vikings" from the north."

txt = "We are the so-called \"Vikings\" from the north."
print(txt)

txt = "I love apples, apple are my favorite fruit"
x = txt.count("apple")
print(x)

txt = "I love apples, apple are my favorite fruit"

x = txt.count("apple", 10, 24)
print(x)

txt = "Hello, And Welcome To My World!"
x = txt.casefold() #lower
print(x)

txt = "banana"
x = txt.center(20) #The center() method will center align the string,
print(x)

txt = "banana"
x = txt.center(20, "O")
print(x)

txt = "Hello, welcome to my world."

x = txt.endswith(".")

print(x)

txt = "H\te\tl\tl\to"

print(txt)
print(txt.expandtabs())
print(txt.expandtabs(2))
print(txt.expandtabs(4))
print(txt.expandtabs(10))

txt = "For only {price:.2f} dollars!"
print(txt.format(price = 49))

txt1 = "My name is {fname}, I'm {age}".format(fname = "John", age = 36)
txt2 = "My name is {0}, I'm {1}".format("John",36)
txt3 = "My name is {}, I'm {}".format("John",36)


txt = "Hello, welcome to my world."
x = txt.index("to")
print(x)

txt = "Company12"
x = txt.isalnum()
print(x)


txt = "\u0033" #unicode for 3
x = txt.isdecimal()
print(x)

txt = "  "     # FOR SPACE
x = txt.isspace()
print(x)

txt = "   s   "
x = txt.isspace()
print(x)

txt = "THIS IS NOW!"
x = txt.isupper()
print(x)

myTuple = ("John", "Peter", "Vicky")
x = "#".join(myTuple)
print(x)

myTuple = ("John", "Peter", "Vicky")
x = " ".join(myTuple)
print(x)

# dictionery converted       ????????????????
myDict = {"name": "John", "country": "Norway"}
mySeparator = "TEST"
Y= "VIP"
x = mySeparator.join(myDict)
Q =Y.join(myDict)
print(Q)


# Python code to demonstrate method to remove i'th character
# using join() + list comprehension
test_str = "GeeksForGeeks"


# Python code to split string in substring manner
Input = "Geeks_for_geeks_is_best"             #//////////////////imp

# Split initialise
split_string = Input.split('_')
# Output list initialise
Output = []
# Iteration
for a in range(len(split_string)):
	temp = split_string[:a + 1]
	temp = "_".join(temp)
	Output.append(temp)
# print output
print(Output)

# Python code to split string in substring manner

# Importing
from itertools import accumulate
# Input initialisation
Input = "Geeks_for_geeks_is_best"
# Using accumulate
Output = [*accumulate(Input.split('_'), lambda temp1, temp2 : '_'.join([temp1, temp2])), ]

# Printing output
print(Output)


# function to remove all consecutive duplicates
# from the string in Python
from itertools import groupby
input = 'aaaaabbbbbb'
def removeAllConsecutive(input):
	# group all consecutive characters based on their
	# order in string and we are only concerned
	# about first character of each consecutive substring
	# in given string, so key value will work for us
	# and we will join these keys without space to
	# generate resultant string
	result = []
	for (key, group) in groupby(input):
		result.append(key)

	print(''.join(result))
if __name__ == "__main__":
	removeAllConsecutive(input)
# Python3 code to demonstrate
# removing consecutive duplicates
# using zip_longest()+ list comprehension      ////////IMP
from itertools import zip_longest




#test_list = [1, 5, 3, 6, 3, 5, 6, 1]
#x = list(set(test_list))
#print(x)

# Python3 code to demonstrate
# Remove duplicate words from Strings in List
# using list comprehension + set() + split()     /////////////IMP

# Initializing list
test_list = ['gfg, best, gfg', 'I, am, I', 'two, two, three']

# Remove duplicate words from Strings in List
# using list comprehension + set() + split()
res = [set(strs.split(", ")) for strs in test_list]

# printing result
print("The list after duplicate words removal is : " + str(res))

# Python3 code to demonstrate
# Tokenizing strings in list of strings
# using list comprehension + split()

# initializing list
test_list = ['Geeks for Geeks', 'is', 'best computer science portal']
# using list comprehension + split()
# Tokenizing strings in list of strings
res = [sub.split() for sub in test_list]
print(res)

# Python3 code to demonstrate working of
# Convert dictionary string values to Dictionaries List              ///////////////////IMP

# initializing string
test_str = "[{'Gfg' : 3, 'Best' : 8}, {'Gfg' : 9, 'Best' : 9}]"

# printing original string
print("The original string is : " + str(test_str))
# eval() used to convert
res = list(eval(test_str))
# printing result
print("Converted list of dictionaries : " + str(res))


# Python3 code to demonstrate working of Convert tuple mixed list to string list
# using map() + tuple() + str() + list comprehension
# initialize list
test_list = [('gfg', 1, True), ('is', False), ('best', 2)]

# printing original list
print("The original list : " + str(test_list))

# Convert tuple mixed list to string list
# using map() + tuple() + str() + list comprehension
res = [tuple(map(str, sub)) for sub in test_list]

# printing result
print("The tuple list after conversion : " + str(res))





# Python3 program to print
# even length words in a string
s = "i am muskan"
def printWords(s):
	# split the string
	s = s.split(' ')
	# iterate in words of string
	for word in s:

		# if length is even
		if len(word) % 2 == 0:
			print(word)
printWords(s)


# Python program to accept the strings                      #######IMP
# which contains all the vowels Function for check if string is accepted or not
string = "SEEquoiaLsdd"
def check(string):
	string = string.lower()

	# set() function convert "aeiou"
	# string into set of characters
	# i.e.vowels = {'a', 'e', 'i', 'o', 'u','t,}
	vowels = set("aeiou")

	# set() function convert empty
	# dictionary into empty set
	s = set({})

	# looping through each
	# character of the string
	for char in string:

		# Check for the character is present inside
		# the vowels set or not. If present, then
		# add into the set s by using add method
		if char in vowels:
			s.add(char)
		else:
			pass

	# check the length of set s equal to length
	# of vowels set or not. If equal, string is
	# accepted otherwise not
	if len(s) == len(vowels):
		print("Accepted")
	else:
		print("Not Accepted")
# Driver code
if __name__ == "__main__":
# calling function
	check(string)



# Driver code
if __name__ == "__main__":
# call count function
	check(string)

# Count the Number of matching characters in
# a pair of string
import re
ip1 = "geeks"
ip2 = "geeksonly"

c = 0
for i in ip1:
	if re.search(i,ip2):
		c=c+1
print("No. of matching characters are ", c)











def uncommon(a,b):
  a=a.split()
  b=b.split()
  k=set(a).symmetric_difference(set(b))
  return k

#Driver code
if __name__=="__main__":
 a="apple banana mango"
 b="banana fruits mango"
print(list(uncommon(a,b)))



# Python program to print largest contiguous array sum
# Function to find the maximum contiguous subarray
# and print its starting and end index
#def maxSubArraySum(a,size):

#	max_so_far = -maxsize - 1
#	max_ending_here = 0
#	start = 0
#	end = 0
#	s = 0

#	for i in range(0,size):

	#	max_ending_here += a[i]

	#	if max_so_far < max_ending_here:
	#		max_so_far = max_ending_here
	#		start = s
	#		end = i

	#	if max_ending_here < 0:
	#		max_ending_here = 0
	#		s = i+1

	#print ("Maximum contiguous sum is %d"%(max_so_far))
	#print ("Starting Index %d"%(start))
	#print ("Ending Index %d"%(end))

# Driver program to test maxSubArraySum
#a = [-2, -3, 4, -1, -2, 1, 5, -3]
#maxSubArraySum(a,len(a))

# initializing string                    //////////////////////////Imp
#test_str = 'geeksforgeeks 33 is best'

# len() finds individual word Frequency
# sum() extracts final Frequency
#res = sum(map(len, test_str.split()))
#print(res)

from abc import ABC, abstractmethod


class Car(ABC):
	def mileage(self):
		pass


class Tesla(Car):
	def mileage(self):
		print("The mileage is 30kmph")


class Suzuki(Car):
	def mileage(self):
		print("The mileage is 25kmph ")


class Duster(Car):
	def mileage(self):
		print("The mileage is 24kmph ")


class Renault(Car):
	def mileage(self):
		print("The mileage is 27kmph ")

# Driver code

t = Tesla()
t.mileage()

r = Renault()
r.mileage()

s = Suzuki()
s.mileage()
d = Duster()
d.mileage()

##Encapsulation
class Person:
    def __init__(self, name, age=0):
        self.name = name
        self.age = age

    def display(self):
        print(self.name)
        print(self.age)

person = Person('Dev', 30)
#accessing using class method
person.display()
#accessing directly from outside
print(person.name)
print(person.age)



##poly
class Rectangle:

	def draw(self):
		print("Drawing a rectangle.")


class Triangle:

	def draw(self):
		print("Drawing a Triangle.")


# common interface
def draw_shape(Shape):
	Shape.draw()


# instantiate objects
A = Rectangle()
B = Triangle()

# passing the object
draw_shape(A)
draw_shape(B)


##inheritance
# Python code to demonstrate how parent constructors
# are called.

# parent class
class Person(object):

	# __init__ is known as the constructor
	def __init__(self, name, idnumber):
		self.name = name
		self.idnumber = idnumber

	def display(self):
		print(self.name)
		print(self.idnumber)

	def details(self):
		print("My name is {}".format(self.name))
		print("IdNumber: {}".format(self.idnumber))


# child class
class Employee(Person):
	def __init__(self, name, idnumber, salary, post):
		self.salary = salary
		self.post = post

		# invoking the __init__ of the parent class
		Person.__init__(self, name, idnumber)

	def details(self):
		print("My name is {}".format(self.name))
		print("IdNumber: {}".format(self.idnumber))
		print("Post: {}".format(self.post))


# creation of an object variable or an instance
a = Employee('Rahul', 886012, 200000, "Intern")

# calling a function of the class Person using
# its instance
a.display()
a.details()


#closures//nested function
# outer function
def function_1(txt):
	# inner function
	def function_2():
		print(txt)

	function_2()


function_1('Python at JavaTpoint')





# Python Program to Convert seconds
# into hours, minutes and seconds

def convert(seconds):
	seconds = seconds % (24 * 3600)
	hour = seconds // 3600
	seconds %= 3600
	minutes = seconds // 60
	seconds %= 60

	return "%2d:%d" % (minutes, seconds)

num = 6
for i in range (2,num):
    if num % i == 0:
        print('not prime')
        break
else:
    print("prime")



# Python Program to find sum of square of first
# n natural numbers. This program avoids
# overflow upto some extent for large value
# of n
# main()
n = 5
def squaresum(n):
	return (n * (n + 1) / 2) * (2 * n + 1) / 3
print(squaresum(n));




# Python program to print
# ASCII Value of Character

c = 'g'
# print the ASCII value of assigned character in c
print("The ASCII value of '" + c + "' is", ord(c))

#Here is a method to print the ASCII value of the characters in a string using python:
print("Enter a String: ", end="")
text = input()
textlength = len(text)
for char in text:
	ascii = ord(char)
	print(char, "\t", ascii)




# Python3 program to print squares
# of first 'n' natural numbers
# wothout using *, / and -

def printSquares(n):
	# Initialize 'square' and
	# first odd number
	square = 0
	odd = 1

	# Calculate and print squares
	for x in range(0, n):
		# Print square
		print(square, end=" ")

		# Update 'square' and 'odd'
		square = square + odd
		odd = odd + 2



# Driver Code
n = 5;
printSquares(n)


# Python program to
# calculate 1^2+2^2+3^2+...
# average of square number
# Function to calculate
# average of square number
def AvgofSquareN(n):
	sum = 0
	for i in range(1, n + 1):
		sum += (i * i)
	return sum / n


# Driver code
n = 5
print(AvgofSquareN(n))

# Python3 implementation to
# find Average of sum of
# first n natural even
# number

# Function to find average of sum of first n even  numbers
#Sum of first n even numbers = n * (n + 1).
def avg_of_even_num(n):
	# sum of first n even
	# numbers
	sum = 0
	for i in range(1, n + 1):
		sum = sum + 2 * i

	# calculating Average
	return sum / n
n = 9
print(avg_of_even_num(n))

# A Python 3 program to find average of
# sum of first n odd natural numbers.
# Returns the Avg of
# first n odd numbers
def avg_of_odd_num(n):
	# sum of first n odd number
	sm = 0
	for i in range(0, n):
		 #sm = sm + (2 * i + 1)   #1,3,5,7,11,13,
          sm =n*n
	# Average of first
	# n odd numbers
	return sm // n


# Driver Code
n = 10
print(avg_of_odd_num(n))

# Python3 code to check if a given
# number is perfect or not

# Returns true if n is perfect
def isPerfect(n):
	# To store sum of divisors
	sum = 1

	# Find all divisors and add them
	i = 2
	while i * i <= n:
		if n % i == 0:
			sum = sum + i + n / i
		i += 1

	# If sum of divisors is equal to
	# n, then n is a perfect number

	return (True if sum == n and n != 1 else False)


# Driver program
print("Below are all perfect numbers till 10000")
n = 2
for n in range(10000):
	if isPerfect(n):
		print(n, " is a perfect number")

mylist = ["a", "b", "a", "c", "c"]
mylist = list(dict.fromkeys(mylist))
print(mylist)


# Python code to reverse a string
# using reversed()



# Python3 code to demonstrate working of Reverse Slicing string
# Using join() + reversed()

# initializing string
test_str = "GeeksforGeeks"

# printing original string
print("The original string is : " + test_str)

# initializing K
K = 7

# Using join() + reversed()
# Reverse Slicing string
res = ''.join(reversed(test_str[0:K]))   #[0:7] and reversed

# printing result
print("The reversed sliced string is : " + res)


# Python3 code to demonstrate working of
# Reverse Incremental String Slicing
# Using list comprehension + list slicing

# initializing string
test_str = "geeks"
# Reverse Incremental String Slicing
# Using list comprehension + list slicing
res = [test_str[-1 : idx : -1] for idx in range(-2, -2 - len(test_str), -1)]
print(res)


# Python3 code to demonstrate working of
# Reverse Incremental String Slicing
# Using loop

# initializing string
test_str = "geeks"

# printing original string
print("The original string is : " + test_str)

# Reverse Incremental String Slicing
# Using loop
res = []
sub = ''
for chr in reversed(test_str):
	sub += chr
	res.append(sub)

# printing result
print("The incremental reverse strings : " + str(res))

# Function to rotate string left and right by d length
input = 'GeeksforGeeks'
d = 2                       # by 1 rotating left  G is going to last position
def rotate(input,d):
	#  by 2  rotating left  Ge is going to last position
	# slice string in two parts for left and right
	Lfirst = input[0 : d]
	Lsecond = input[d :]
	Rfirst = input[0 : len(input)-d]
	Rsecond = input[len(input)-d : ]

	# now concatenate two parts together
	print ("Left Rotation : ", (Lsecond + Lfirst) )
	print ("Right Rotation : ", (Rsecond + Rfirst))

# Driver program
if __name__ == "__main__":
     rotate(input,d)



# Python3 code to demonstrate working of
# Reverse Interval Slicing String
# Using String Slicing 1

# initializing string
test_str = "geeksforgeeks"

# initializing Interval
K = 2

# Reverse Interval Slicing String     /////IMP
# Using String Slicing 1
res = test_str[::K][::-1]

# printing result
print("The reverse Interval Slice : " + str(res))


# Reversing a tuple using slicing technique
# New tuple is created
def Reverse(tuples):
	new_tup = tuples[::-1]
	return new_tup


# Driver Code
tuples = ('z', 'a', 'd', 'f', 'g', 'e', 'e', 'k')
print(Reverse(tuples))




# Python3 program to find simple interest
# for given principal amount, time and
# rate of interest.


def simple_interest(p, t, r):
	print('The principal is', p)
	print('The time period is', t)
	print('The rate of interest is', r)

	si = (p * t * r) / 100

	print('The Simple Interest is', si)
	return si


# Driver code
simple_interest(8, 6, 8)


#python
# Python program to illustrate
# enumerate function
l1 = ["eat","sleep","repeat"]
s1 = "geek"

# creating enumerate objects
obj1 = enumerate(l1)
obj2 = enumerate(s1)

print ("Return type:",type(obj1))
print (list(enumerate(l1)))

# changing start index to 2 from 0
print (list(enumerate(s1,2)))


#Create a tuple from a list
# List of numbers

listOfNumbers = [12 , 34, 45, 22, 33 ]
tupleObj = tuple(listOfNumbers)
print(tupleObj)


#Append an element in Tuple at end
tupleObj = (12 , 34, 45, 22, 33 )
tupleObj = tupleObj + (19 ,)
print(tupleObj)

#Insert an element at specific position in tuple
tupleObj = (12 , 34, 45, 22, 33 )
n = 2
# Sliced copy containing elements from 0 to n-1
tupleObj[ : n]
# Sliced copy containing elements from n to end
tupleObj[n : ]
#Now join these two sliced copies with new elements in between

tupleObj = tupleObj[ : n ] + (19 ,) + tupleObj[n : ]
print(tupleObj)# Insert 19 in tuple at index 2

#Modify / Replace/del the element at specific index in tuple
#How to add or append values to a set
#Add a single element to the set
sample_set = {11, 12, "Hello", 13, "Hi"}
# Add a single element in set
sample_set.add(15)
print(sample_set)

#Adding a duplicate element to the set
sample_set = {11, 12, "Hello", 13, "Hi"}
# If element is already present the add() function will not do anything
sample_set.add("Hello")
print(sample_set)

#Adding immutable objects to the set using add() function
sample_set = {11, 12, "Hello", 13, "Hi"}
# Add a tuple in set
sample_set.add((10, 20))
print(sample_set)

#Adding a mutable object like list to the set will raise TypeError
sample_set = {11, 12, "Hello", 13, "Hi"}
# Pass a list to add() will raise Error
#sample_set.add([21, 31])
#print(sample_set)

sample_set = {11, 12, "Hello", 13, "Hi"}
# Add multiple elements in set by passing them as a tuple
sample_set.update((10, 20, 30))
print('Set contents: ')
print(sample_set)



#Adding elements from multiple sequences to the set
list_1 = ['a', 22, 23]
list_2 = [33, 34, 35]
sample_tuple = (31, 32)
#Now we want to add all the elements in above two lists and a tuple to the set. We can do that using update() function,
sample_set = {11, 12, "Hello", 13, "Hi"}

# Add multiple elements from different sequences to the set
sample_set.update(list_1, sample_tuple , list_2)

print(sample_set)

#Adding dictionary keys to the set
student_dict = {'John': 11, 'Rtika': 12, 'Aadi': 15}
sample_set = set()
sample_set.update(student_dict.keys())
print(sample_set)

#values
student_dict = {'John': 11, 'Ritika': 12, 'Aadi': 15}
sample_set = set()
sample_set.update(student_dict.values())
print(sample_set)


#max() function explained with examples
#List of numbers
listOfNum = [22, 34, 11, 33, 10, 35, 19, 33, 9, 10]

#As list is an Iterable, so to find the maximum value in the list we can directly pass it to the max() function i.e.
# Find maximum value in a list
maxValue = max(listOfNum)
print('Maximum value in List : ', maxValue)

sampleStr = 'this is sample string'
#Find the character with max value in a String using max()
#As String is an Iterable, so to find the character with maximum ASCII value in the string we can directly pass it to the max() function i.e.
# Find character with max ASCII value in string
maxValue = max(sampleStr)
print('Character with max ASCII value : ', maxValue)


#Find max string from list of Strings based on alphabetical order using max()
listOfStr = ['hi', 'this', 'is', 'a', 'small', 'string', 'with', 'msg']

#As list is an Iterable, so to find the maximum string based on alphabetical order
# in the list we can directly pass it to the max() function i.e.
# Get string with max value in list of string based on alphabetical
maxValue = max(listOfStr)
print(maxValue)


# Python code to demonstrate the working of
# chain.from_iterable() and compress()
# importing "itertools" for iterator operations
import itertools

# initializing list 1
li1 = [1, 4, 5, 7]

# initializing list 2
li2 = [1, 6, 5, 9]

# initializing list 3
li3 = [8, 10, 5, 4]

# initializing list of list
li4 = [li1, li2, li3]

# using chain.from_iterable() to print all elements of lists
print ("All values in mentioned chain are : ",end="")
print (list(itertools.chain.from_iterable(li4)))

# using compress() selectively print data values
print ("The compressed values in string are : ",end="")
print (list(itertools.compress('GEEKSFORGEEKS',[1,0,0,0,0,1,0,0,1,0,0,0,0])))



# Python code to demonstrate the working of
# dropwhile() and filterfalse()
# importing "itertools" for iterator operations
import itertools

# initializing list
li = [2, 4, 5, 7, 8]

# using dropwhile() to start displaying after condition is false
print ("The values after condition returns false : ",end="")
print (list(itertools.dropwhile(lambda x : x%2==0,li)))


# using filterfalse() to print false values
print ("The values that return false to function are : ",end="")
print (list(itertools.filterfalse(lambda x : x%2==0,li)))



# Python code to demonstrate the working of
# accumulate() and chain()
# importing "itertools" for iterator operations
import itertools

# importing "operator" for operator operations
import operator

# initializing list 1
li1 = [1, 4, 5, 7]

# initializing list 2
li2 = [1, 6, 5, 9]

# initializing list 3
li3 = [8, 10, 5, 4]

# using accumulate()
# prints the successive summation of elements
print ("The sum after each iteration is : ",end="")
print (list(itertools.accumulate(li1)))

# using accumulate()
# prints the successive multiplication of elements
print ("The product after each iteration is : ",end="")
print (list(itertools.accumulate(li1,operator.mul)))

# using chain() to print all elements of lists
print ("All values in mentioned chain are : ",end="")
print (list(itertools.chain(li1,li2,li3)))

# Python code to demonstrate working of
# append(), appendleft(), pop(), and popleft()

# importing "collections" for deque operations
import collections

# initializing deque
de = collections.deque([1,2,3])

# using append() to insert element at right end
# inserts 4 at the end of deque
de.append(4)

# printing modified deque
print ("The deque after appending at right is : ")
print (de)

# using appendleft() to insert element at left end
# inserts 6 at the beginning of deque
de.appendleft(6)

# printing modified deque
print ("The deque after appending at left is : ")
print (de)

# using pop() to delete element from right end
# deletes 4 from the right end of deque
de.pop()

# printing modified deque
print ("The deque after deleting from right is : ")
print (de)

# using popleft() to delete element from left end
# deletes 6 from the left end of deque
de.popleft()

# printing modified deque
print ("The deque after deleting from left is : ")
print (de)

# Python code to demonstrate namedtuple() and
# Access by name, index and getattr() importing "collections" for namedtuple()
import collections

# Declaring namedtuple()
Student = collections.namedtuple('Student',['name','age','DOB'])

# Adding values
S = Student('Nandini','19','2541997')

# Access using index
print ("The Student age using index is : ",end ="")
print (S[1])

# Access using name
print ("The Student name using keyname is : ",end ="")
print (S.name)

# Access using getattr()
print ("The Student DOB using getattr() is : ",end ="")
print (getattr(S,'DOB'))

# importing the module
#How to get the first and last elements of Deque in Python?
from collections import deque

# creating a deque
dq = deque(['Geeks', 'for', 'Geeks', 'is', 'good'])

# displaying the deque
print(dq)

# fetching and deleting the first element
print(dq.popleft())
# fetching and deleting the last element
print(dq.pop())

# displaying the deque
print(dq)

# Python code to convert list of tuple into list
# by joining elements of tuple

# Input list initialisation
Input = [('Hello', 'There'), ('Namastey', 'India'), ('Incredible', 'India')]

# using map and join
Output = list(map('_'.join, Input))

# printing output
print(Output)

# A Python program to show different
# ways to create Counter
from collections import Counter

# With sequence of items
print(Counter(['B','B','A','B','C','A','B','A','C']))

# with dictionary
print(Counter({'A':3, 'B':5, 'C':2}))


# with keyword arguments
print(Counter(A=3, B=5, C=2))



#An OrderedDict is also a sub-class of dictionary but unlike dictionary,
# it remembers the order in which the keys were inserted.
# A Python program to demonstrate working
# of OrderedDict

from collections import OrderedDict

print("This is a Dict:\n")
d = {}
d['a'] = 1
d['b'] = 2
d['c'] = 3
d['d'] = 4

for key, value in d.items():
	print(key, value)

print("\nThis is an Ordered Dict:\n")
od = OrderedDict()
od['a'] = 1
od['b'] = 2
od['c'] = 3
od['d'] = 4

for key, value in od.items():
	print(key, value)


#A ChainMap encapsulates many dictionaries into a single unit and returns a list of dictionaries.
# Python program to demonstrate
# ChainMap
from collections import ChainMap

d1 = {'a': 1, 'b': 2}
d2 = {'c': 3, 'd': 4}
d3 = {'e': 5, 'f': 6}

# Defining the chainmap
c = ChainMap(d1, d2, d3)

print(c)

#Accessing Keys and Values from ChainMap
#Values from ChainMap can be accessed using the key name.
#They can also be accessed by using the keys() and values() method.
# Python program to demonstrate
# ChainMap


from collections import ChainMap

d1 = {'a': 1, 'b': 2}
d2 = {'c': 3, 'd': 4}
d3 = {'e': 5, 'f': 6}

# Defining the chainmap
c = ChainMap(d1, d2, d3)

# Accessing Values using key name
print(c['a'])

# Accesing values using values()
# method
print(c.values())

# Accessing keys using keys()
# method
print(c.keys())



#Adding new dictionary
#A new dictionary can be added by using the new_child() method.
#The newly added dictionary is added at the beginning of the ChainMap.

# Python code to demonstrate ChainMap and
# new_child()

import collections

# initializing dictionaries
dic1 = { 'a' : 1, 'b' : 2 }
dic2 = { 'b' : 3, 'c' : 4 }
dic3 = { 'f' : 5 }

# initializing ChainMap
chain = collections.ChainMap(dic1, dic2)

# printing chainMap
print ("All the ChainMap contents are : ")
print (chain)

# using new_child() to add new dictionary
chain1 = chain.new_child(dic3)

# printing chainMap
print ("Displaying new ChainMap : ")
print (chain1)

#The itertools is a module in Python having a collection of functions that are used for handling iterators.
# They make iterating through the iterables like lists and strings very easily.
# One such itertools function is chain().



from itertools import chain

# a list of odd numbers
odd = [1, 3, 5, 7, 9]

# a list of even numbers
even = [2, 4, 6, 8, 10]

# chaining odd and even numbers
numbers = list(chain(odd, even))

print(numbers)

from itertools import chain

# some consonants
consonants = ['d', 'f', 'k', 'l', 'n', 'p']

# some vowels
vowels = ['a', 'e', 'i', 'o', 'u']

# resultatnt list
res = list(chain(consonants, vowels))


# sorting the list
res.sort()

print(res)



# Python3 code to demonstrate
# rotation of list
# using slice

# initializing list
test_list = [1, 4, 6, 7, 2]

# printing original list
print ("Original list : " + str(test_list))

# using slicing to left rotate by 3
test_list = test_list[1:] + test_list[:1]

# Printing list after left rotate
print ("List after left rotate by 3 : " + str(test_list))

# using slicing to right rotate by 3
# back to Original
test_list = test_list[-1:] + test_list[:1]


# Printing after right rotate
print ("List after right rotate by 3(back to original) : "+ str(test_list))

text="092.168.010.00/24"
t = text.strip(",0")
print(t)

# Right Rotating a list to n positions
n = 3   #take 2 as eg.

list_1 = [1, 2, 3, 4, 5, 6]
list_1 = (list_1[-n:] + list_1[:-n])

print(list_1)


# Python code to sort a list of tuples
# according to given key.

# get the last key.
def last(n):
	return n[m]

# function to sort the tuple
def sort(tuples):

	# We pass used defined function last
	# as a parameter.
	return sorted(tuples, key = last)

# driver code
a = [(23, 45, 20), (25, 44, 39), (89, 40, 23)]
m = 2
print("Sorted:"),
print(sort(a))

# Python3 code to demonstrate
# sort list of tuples according to second
# using sorted() + index() + lambda

# initializing list of tuples
test_list = [('a', 2), ('c', 3), ('d', 4)]

# initializing sort order
sort_order = [4, 2, 3]

# printing the original list
print ("The original list is : " + str(test_list))

# printing sort order list
print ("The sort order list is : " + str(sort_order))

# using sorted() + index() + lambda
# sort list of tuples according to second
res = list(sorted(test_list,key = lambda i: sort_order.index(i[1])))

# printing result
print ("The list after appropriate sorting : " + str(res))


# Python code to count unique
# tuples in list of list

# Importing
from collections import Counter
from itertools import chain

# List initialization
Input = [[('hi', 'bye')], [('Geeks', 'forGeeks')],
		[('a', 'b')], [('hi', 'bye')], [('a', 'b')]]

# Using counter and chain
Output = Counter(chain(*Input))

# Printing output
print(Output)


####OOP
newres={n:n**3 for n in  range(10) if n%2==0}
print(newres)


my_list=[1,2,3,4,5,6,7,8,10,9]
res=[n for n in my_list if n%2==0]
print(res)



res= {n for n in range(20) if n % 2 == 0 and n % 3 == 0}
print(res)



res=[n for n in range(20)  if n%2==0 and n%3==0]
print(res)





# a list contains both even and odd numbers.
seq = [0, 1, 2, 3, 5, 8, 13]

# result contains odd numbers of the list
result = filter(lambda x: x % 2 != 0, seq)
print(list(result))

# result contains even numbers of the list
result = filter(lambda x: x % 2 == 0, seq)
print(list(result))



num= [ n for n in range(10)]
res=list(filter(lambda num:num%2==0,num))
print(res)


num=[ n for n in range(10)]
res=list(map(lambda num:num**2,num))
print(res)

x = 5
y = 10

x, y = y, x
print("x =", x)
print("y =", y)

add = lambda a, b: a + b

print(add(10, 20))


s='aaaabbbbccz'
output=''
previous=s[0]
c=1
i=1
while i<len(s):
    if s[i]==previous:
        c=c+1
    else:
        output=output+str(c)+previous
        previous=s[i]
        c=1
    if i ==len(s)-1:
        output=output+str(c)+previous
    i=i+1
print(output)



# Python3 code to demonstrate working of
# Reverse Interval Slicing String
# Using String Slicing 1

# initializing string
test_str = "easebuzz"

# printing original string
print("The original string is : " + test_str)

# initializing Interval
K = 2

# Reverse Interval Slicing String     /////IMP
# Using String Slicing 1
res = test_str[::K][::-1]

# printing result
print("The reverse Interval Slice : " + str(res))

s=input("Enter Some String:")
print("Characters at Even Position:",s[0::2])
print("Characters at Odd Position:",s[1::2])



s= "one two three four five six"
I1=s.split()
I=[]
i=0
while i<len(I1):
    if i%2==0:            #if it is a even index
        I.append(I1[i])   ##if it presennt at even index dont replect changes

    else:
        I.append(I1[i][::-1])   #odd index
    i=i+1
    output=" ".join(I)
print(output)

def findDuplicates(items):
    """ This function returns dict of duplicates items in Iterable
        and how much times it gets repeated in key value pair"""
    result = {}
    item = sorted(items)
    for i in item:
        if item.count(i) > 1:
            result.update({i: items.count(i)})
    return result


print(findDuplicates([1, 2, 3, 4, 3, 4, 2, 7, 4, 7, 8]))
# output will be {2: 2, 3: 2, 4: 3, 7: 2}







my_list=[1,2,3,4,5,2,3,7,1,2]
new_list=list(set(my_list))
print(new_list)



# Initialize array
arr = [25, 11, 7, 75, 56];

# Initialize max with first element of array.
max = arr[0];

# Loop through the array
for i in range(0, len(arr)):
    # Compare elements of array with max
    if (arr[i] > max):
        max = arr[i];

print(max)






mystr = "banana"

for x in mystr:
  print(x)

mytuple = ("apple", "banana", "cherry")

for x in mytuple:
  print(x)


#args
# Python program to illustrate
# *args for variable number of arguments
def myFun(*argv):
    for arg in argv:
        print(arg)


myFun('Hello', 'Welcome', 'to', 'GeeksforGeeks')


#kwargs
# Python program to illustrate **kwargs for
# variable number of keyword arguments with
# one extra argument.

def myFun(arg1, **kwargs):
	for key, value in kwargs.items():
		print ("%s == %s" %(key, value))

# Driver code
myFun("Hi", first ='Geeks', mid ='for', last='Geeks')



# Python program to demonstrate single inheritance
# Base class
class Parent:
	def func1(self):
		print("This function is in parent class.")

# Derived class
class Child(Parent):
	def func2(self):
		print("This function is in child class.")

# Driver's code
object = Child()
object.func1()
object.func2()




# Multiple Inheritance using two classes:
class Father():
    def Driving(self):
        print("Father Enjoys Driving")
class Mother():
    def Cooking(self):
        print("Mother Enjoys Cooking")
class Child(Father, Mother):
    def Playing(self):
        print("Child Loves Playing")
c = Child()
c.Driving()
c.Cooking()
c.Playing()






#multilevel inheritance
class Father():
    def showF(self):
        print("father method is called")

class Son(Father):
    def showS(self):
        print("Son  method is called")

class Grandson(Son):
    def showG(self):
        print("Grandson method is called")
g=Grandson()
g.showG()  #by using this object you can access the alll methods
g.showF()
g.showF()



class Father():
    def __init__(self):
        super().__init__()
        print("Father class cons")
    def showF(self):
        print("father method is called")

class Son(Father):
    def __init__(self):
        super().__init__()
        print("son class c")

    def showS(self):
        print("Son  method is called")

class Grandson(Son):
    def __init__(self):
        super().__init__()     #calling son class constructer
        print("grandson contr called")
    def showG(self):
        print("Grandson method is called")
g=Grandson()

#exception handling
# Program to handle multiple errors with one
# except statement
# Python 3

def fun(a):
    if a < 4:
        # throws ZeroDivisionError for a = 3
        b = a / (a - 3)

    # throws NameError if a >= 4
    print("Value of b = ", b)


try:
    fun(3)
    fun(5)

# note that braces () are necessary here for
# multiple exceptions
except ZeroDivisionError:
    print("ZeroDivisionError Occurred and Handled")
except NameError:
    print("NameError Occurred and Handled")

finally:
    # this block is always executed
    # regardless of exception generation.
    print('This is always executed')

#generator eg...
def simple():
    for i in range(10):
        if i%2==0:
            yield i
for i in simple():
    print(i)



#-----------------------------------------------------------------------------------





def find_sum(arr,sum):
    arr.sort()
    left=0
    right=len(arr)-1
    while (left<=right):
        if(arr[left]+arr[right]>sum):
            right=right-1
        elif(arr[left]+arr[right]<sum):
            left=left+1

        elif (arr[left] + arr[right] ==sum):
            print("values are",arr[left] ,"&" ,arr[right])
            right=right+1
            left=left+1
arr=[1,2,3,4,5,6,7,8,9]
sum=8
find_sum(arr,sum)


lambda_fun= lambda x,y:x+y
print(lambda_fun(5,6))




def decor1(num):
    def inner():
        b=num()
        multi=b*5
        return multi
    return inner
def decor(num):
    def inner():
        a=num()
        add=a+5
        return add
    return inner
def num():
    return 10
num=decor(decor1(num))
print(num())



def simple():
    for i in range(10):
        if i%2==0:
            yield i

for i in simple():
    print(i)


new_list = [('Germany',120), ('France',110) , ('England',40) , ('Japan',184), ('China',20)]
new_element=0
new_element_len=len(new_list)
for k in range (0,new_element_len):
    for l in range(0,new_element_len-k-1):
        if (new_list[l][new_element]>new_list[l+1][new_element]):
            new_temp=new_list[l]
            new_list[l]=new_list[l+1]
            new_list[l+1]=new_temp
print(new_list)




from collections import defaultdict
string="wgverfgvfvrebg"
def count_dups(string):
    count=defaultdict(int)
    for i in range(len(string)):
        count[string[i]]+=1

    for i in count:
        if count[i]>1:
            print(i,"count=",count[i])
print(count_dups(string))












g = "My name is IRONMAN" #reverse the string
print(str(g[::-1]))

s="deshmukh"
print(str(s[::-1]))

from itertools import zip_longest
x =[1, 2, 3, 4, 5, 6, 7]
y =[8, 9, 10]
z = list(zip_longest(x, y))
print(z)

for x in zip(range(10),range(5)):
    print(x)

import itertools
for x in itertools.zip_longest(range(10),range(5)):
    print(x)

s="vipul deshmukh"
res=" ".join(map(lambda s:s[:-1]+s[-1].upper(),s.title().split()))
print(res)

s="vipul deshmukh"
I1=s.split()
I=[]
i=0
while i<len(I1):
    I.append(I1[i][::-1])
    i=i+1
    output=" ".join(I)
print(output)





def decor(num):
    def inner():
        a=num()
        add=a+5
        return add
    return inner
@decor
def num():
    return 10        # want to enhance this function withput changing structure.dont modified
print(num())

my_list=[10, 20, 30, 20, 20, 30, 40,50, -20, 60, 60, -20, -20]
l=[]
for i in my_list:
    if i not in l:
        l.append(i)
print(l)





l=[-2,4,3]
m=map(lambda x:x*2,l)
print(m)

i=2,10
j=3,5
add=i+j
print(add)

word="javatpoint"
print(*word)




i={4,5,6}
i.update({2,3,4})
print(i)
#recursive
def countdown(n):
    while n >= 0:
        print(n)
        n -= 1
countdown(5)










s1='abcdefg'
s2='xyz'
s3='12345'
i=j=k=0
while i<len(s1) or j<len(s2) or k<len(s3):
    output=''
    if i<len(s1):
        output=output+s1[i]
        i=i+1
    if j<len(s2):
        output=output+s2[j]
        j=j+1
    if k<len(s3):
        output=output+s3[k]
        k=k+1
print(output)






string="s3d4f5"
output=''
for ch in string:
    if ch.isalpha():     #if it is alpha symbol save to x
        x=ch
    else:
        d=int(ch)         ##conver alphabet symbol ito string
        output=output+x*d         #multiply previous alphabet symbol to int(digit no of time)
                   # >>string into string not gives error

print(output)


string="s3d4f5"
output=''
for ch in string:
    if ch.isalpha():     #if it is alpha symbol save to x
        x=ch
    else:
        d=int(ch)         ##conver alphabet symbol ito string>>always found in string format
        output=output+x*d         #multiply previous alphabet symbol to int(digit no of time)
                   # >>string into string not gives error

output="".join(sorted(output))
print(output)

s="a4k3b2"
output=''
for ch in s:
    if ch.isalpha():   #first of all check the chr is alpha or not,,if yes then print previous chracters as  alpha
        output=output+ch #chr(ord(a))>>a==97+4>>101>>chr(101)>>e
        previous=ch
    else:      ##if not alpha symobol
        output=output+chr(ord(previous)+int(ch))   #chr() is used for converting an Integer to a Character,
                                             # while the function ord() is used to do the specified the unicode,
                                           # i.e, convert a Character to an Integer
print(output)

#chr(ord(a))>>a==97+4>>101>>chr(101)>>e

#ord >>>unicode of chr
#uni of a ord(a)>>97
#chr>>chr associates with no>>chr(98)>>b









string="abcd"
count=0
for i in range(0,len(string)):  #iterate over till the last element
    if (string[i]!=''):             #avoid spaces
        count=count+1;
print(str(count))






import sys
sys.exit(0)







def find_largest(arr):
    second_largest=arr[0]         # if we want to find second element need two variable
    largest=arr[0]               #check the no be
    for i in range (len(arr)):    # so iterate over the  and arr
        if arr[i]>largest:         # so check the index between 0 and 1 then 1,2 res
            largest=arr[i]         # maxm of two elements
    for i in range(len(arr)):
        if arr[i]>second_largest and   arr[i]!=largest:   # now search the element till the end of the list
            second_largest=arr[i]
    return second_largest
print(find_largest([12,34,56,78,45,98]))







result =list(filter(lambda x:x>5,range(8)))
print(result)




my_list = [-15, -26, 15, 1, 23, -64, 23, 76]
new_list=[]
while  my_list:
    min=my_list[0]
    for i in my_list:
        if i>min:
            min=i
    new_list.append(min)
    my_list.remove(min)
print(new_list)



string="evcefqaEceq"
def least_chr(string):
    print(string)
    ch={}
    for i in string:
        if i in ch:
            ch[i]=ch[i]+1
        else:
            ch[i]=1
    print(ch)
    result=min(ch,key=ch.get)
    print(result)
print(least_chr(string))




s1=input("enter a string1")
s2=input("enter a string2")
output=''
i,j=0,0
while i<len(s1)  or j< len(s2):
    if i<len(s1):
        output=output+s1[i]
        i+=1
        if j<len(s2):
            output=output+s2[j]
            j+=1
print(output)








num=int(input("enter a no"))
temp=num
rev=0
while (num>0):
    temp=num%10
    rev=rev*10+digit
    num=num//10
if (temp==rev):
    print("is a palin")
else:
    print("not a palindroem")













def find_largest(arr):  # find _largest
    second_largest=arr[0]
    largest=arr[0]
    for i in range(len(arr)):
        if arr[i]>largest:
            largest=arr[i]
    for i in range(len(arr)):
        if arr[i]>second_largest  and arr[i]!="largest":
            second_largest=arr[i]
    return second_largest
print(find_largest([12,4,57,98,67]))















# Python3 program to Convert characters
# of a string to opposite case

# Function to convert characters
# of a string to opposite case
def convertOpposite(str):
	ln = len(str)

	# Conversion according to ASCII values
	for i in range(ln):
		if str[i] >= 'a' and str[i] <= 'z':

			# Con vert lowercase to uppercase
			str[i] = chr(ord(str[i]) - 32)

		elif str[i] >= 'A' and str[i] <= 'Z':

			# Convert lowercase to uppercase
			str[i] = chr(ord(str[i]) + 32)

# Driver code
if __name__ == "__main__":
	str = "GeEkSfOrGeEkS"
	str = list(str)

	# Calling the Function
	convertOpposite(str)

	str = ''.join(str)
	print(str)


def decor(num):
    def inner():
        a=num()
        add=a+5
        return add
    return inner
@decor
def num():
    return 10
print(num())


'''uuid = "56cd5754-37c7-46ed-899d-2fc545bfd566"
new_list=[]
alpha=[]
digit=[]'''





def sample(args):
    args.insert(args.index(args[-1]),2)
    args.pop(0)
numbers=replica=[3,4,5,6]
sample(replica)
print(replica)




from copy import copy
class sample:
    pass
a=sample()
a.lst=[1,2,3]
a.str='hacker'
b=copy(a)
a.lst.append('earth')
a.str='python'
print (b.str)

t=[(2,1),(1,1),(2,4),(2,6),(7,5),(6,4)]
result={}
for i,j in t:
    result.setdefault(j,[]).append(i)
print(result)

string="erhgegsdhgfd"
l=[]
for i in string:
    if i not in l:
        l.append(i)
print(l)

#a=[i*3 for n in range(150)]
#b=[i*3 for n in range(150)]
def compute(prog):
    def computeInside(*args,**kwargs):
        return prog(*args,**kwargs)+1
    return computeInside
@compute
def result(n):
    return n-4
print(result(5))


l1=[2,'s',4]
l2=['m','1',10]
print(l1+l2*2**2)

from collections import Counter
def chars(s1,s2):
    d1=Counter(s1)
    d2 = Counter(s2)
    d=d1&d2
    if len(d)==0:
        return 0
    chars=list(d.elements())
    chars=sorted(chars)
    return ''.join(chars)
s1='python'
s2='hacjerth'
print(chars(s1,s2))


l1=['a','b','c','d','e']
print(l1[10:])   #empty

def multipliers():
    return [lambda x:i*x for i in range(4)]
print(list(m(2) for m in multipliers())) #genr object


def numbers(n):
    for i in n:
        yield (i**2)
cubes=numbers([2,6,1,9,5])
print(list(sorted(cubes)))


#l=["hackerearth","python","test"]
#vipl=iter[l]
#next(vipl)
#print(tuple(next(vipl)))

#vip=iter([3,4,5])
#next(vip)
#stop iteration  Ans..

list=[[]]*5
list[0].append(10)
list[1].append(20)
list.append(30)

'''

words=["bay","cat","boy","fan"]
res=list(filter(lambda word:word.startswith("b"),words))
print(res)


l=['12','34','5']
t=tuple(map(list,(list(set(l)))))
print(sorted(t,key=lambda q:(q[-1])))'''






def sample(args):
    args.insert(args.index(args[-1]),2)
    args.pop(0)
numbers=replica=[3,4,5,6]
sample(replica)
print(replica)




from copy import copy
class sample:
    pass
a=sample()
a.lst=[1,2,3]
a.str='hacker'
b=copy(a)
a.lst.append('earth')
a.str='python'
print (b.str)







s='aaaabbbbccz'
output=''
previous=s[0]
c=1
i=1
while i<len(s):
    if s[i]==previous:
        c=c+1
    else:
        output=output+str(c)+previous
        previous=s[i]
        c=1
    if i ==len(s)-1:
        output=output+str(c)+previous
    i=i+1
print(output)




def encode(message):
	encoded_message = ""
	i = 0

	while (i <= len(message)-1):
		count = 1
		ch = message[i]
		j = i
		while (j < len(message)-1):
			if (message[j] == message[j+1]):
				count = count+1
				j = j+1
			else:
				break
		encoded_message=encoded_message+str(count)+ch
		i = j+1
	return encoded_message

#Provide different values for message and test your program
encoded_message=encode("ABBBBCCCCCCCCAB")
print(encoded_message)





def prime_num(start,end):
    for n in range(start,end):
        if n>1:
            for i in range(2, n // 2 + 1):
                if n % i == 0:
                    break
            else:
                print(n)
prime_num(1,10)







# A default function for Prime checking conditions
def PrimeChecker(a):
    # Checking that given number is more than 1
    if a > 1:
        # Iterating over the given number with for loop
        for j in range(2, int(a/2) + 1):
            # If the given number is divisible or not
            if (a % j) == 0:
                print(a, "is not a prime number")
                break
        # Else it is a prime number
        else:
            print(a, "is a prime number")
    # If the given number is 1
    else:
        print(a, "is not a prime number")
# Taking an input number from the user
a = int(input("Enter an input number:"))
# Printing result
PrimeChecker(a)








# Python3 program to Convert characters
# of a string to opposite case

# Function to convert characters
# of a string to opposite case
def convertOpposite(str):
	ln = len(str)

	# Conversion according to ASCII values
	for i in range(ln):
		if str[i] >= 'a' and str[i] <= 'z':

			# Convert lowercase to uppercase
			str[i] = chr(ord(str[i]) - 32)

		elif str[i] >= 'A' and str[i] <= 'Z':

			# Convert lowercase to uppercase
			str[i] = chr(ord(str[i]) + 32)

# Driver code
if __name__ == "__main__":
	str = "GeEkSfOrGeEkS"
	str = list(str)

	# Calling the Function
	convertOpposite(str)

	str = ''.join(str)
	print(str)

# This code is contributed by
# sanjeev2552


# Python program to find second largest
# number in a list
def findLargest(arr):
	secondLargest = arr[0]
	largest = arr[0]
	for i in range(len(arr)):
		if arr[i] > largest:
			largest = arr[i]

	for i in range(len(arr)):
		if arr[i] > secondLargest and arr[i] != largest:
			secondLargest = arr[i]

	return secondLargest


print(findLargest([10, 20, 4, 45, 99]))




# Python program to check if the number is an Armstrong number or not

# take input from the user
num = int(input("Enter a number: "))

# initialize sum
sum = 0

# find the sum of the cube of each digit
temp = num
while temp > 0:
   digit = temp % 10
   sum += digit ** 3
   temp //= 10

# display the result
if num == sum:
   print(num,"is an Armstrong number")
else:
   print(num,"is not an Armstrong number")

# Program to check Armstrong numbers in a certain interval

lower = int(input("Enter lower range: "))
upper = int(input("Enter upper range: "))

for num in range(lower, upper + 1):
    sum = 0
    temp = num
    while temp > 0:
        digit = temp % 10
        sum += digit ** 3
        temp //= 10
        if num == sum:
            print(num)


# Function to get sum of digits

Number = int(input("Please Enter any Number: "))
Sum = 0

while(Number > 0):
    Reminder = Number % 10
    Sum = Sum + Reminder
    Number = Number //10

print("\n Sum of the digits of Given Number = %d" %Sum)


s='aaaabbbbccz'
output=''
previous=s[0]
c=1
i=1
while i<len(s):
    if s[i]==previous:
        c=c+1
    else:
        output=output+str(c)+previous
        previous=s[i]
        c=1
    if i ==len(s)-1:
        output=output+str(c)+previous
    i=i+1
print(output)




s='aaaabbbbccz'
output=''
previous=s[0]
c=1
i=1
while i<len(s):
    if s[i]==previous:
        c=c+1
    else:
        output=output+str(c)+previous
        previous=s[i]
        c=1
    if i ==len(s)-1:
        output=output+str(c)+previous
    i=i+1
print(output)







#Input: 'one two three four five six seven'
#Output: 'one owt three ruof five xis seven'
s = input('Enter Some String1:')
I = s.split()
I1 = []
i = 0
while i<len(I):
	if (i%2 == 0):
		I1.append(I[i])
	else:
		I1.append(I[i][::-1])
		i = i + 1
		output = ' '.join(I1)

print('output String:',output)






##prime
##function which receive integer.
def prime(n):
    if n<=1:
        return 0
    if n==2:
        return 1
    else:
        for i in range(2,n):
            if(n%i)==0:
                return 0
        return 1
#type casting string to integer
x=int(input("enter a integer number "))
#function call
y=prime(x)
if y==1:
    print("given number is prime number")
else:
    print("given number is not a prime number")








# A default function for Prime checking conditions
def PrimeChecker(a):
    # Checking that given number is more than 1
    if a > 1:
        # Iterating over the given number with for loop
        for j in range(2, int(a/2) + 1):
            # If the given number is divisible or not
            if (a % j) == 0:
                print(a, "is not a prime number")
                break
        # Else it is a prime number
        else:
            print(a, "is a prime number")
    # If the given number is 1
    else:
        print(a, "is not a prime number")
# Taking an input number from the user
a = int(input("Enter an input number:"))
# Printing result
PrimeChecker(a)


















#list to dictionry
given_lst = ['a', 1, 'b', 2, 'c', 3]
value = 'vipul',
d =dict.fromkeys(given_lst)
print(d)

#tuple into dictionery
keys = ['a', 1, 'b', 2, 'c', 3]
value = 'vipul','vaibhav','viraj'
d =dict.fromkeys(keys,value)
print(d)

#getmethod
car ={
    "name1":"Audi",
     "name2" :"bmw",
}
f =car.get("name2")
print(f)

#Return the dictionary's key-value pairs:items
car ={
    "name1":"Audi",
     "name2" :"bmw",
}
f =car.items()
print(f)
#update
name ={
    "vipul":"Audi",
    "viraj": "bmw",
}
f =name.items()
name['viraj'] =['mustang']
print(f)
#keys
car ={
    'name1':'bmw',
    'name2':'Audi',
    'name3':'mustanfg'

}
x=  car.keys()
car['name4']=['ferrari'] #The keys() method returns a view object. T
# The view object contains the keys of the dictionary, as a list.
print(x)

car = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

car.pop("year")#Removes the element with the specified key

print(car)

car = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964,
  "name3": 'mustanfg'
}


'''
car ={
    "brand": "Audi",
    "year":"2025",
    "year":"2025",
    "model":"wes"
}
#print(car['year'])
x = car.get('brand')
y = car.get ('year')
print(x)
print(y)

 '''
car ={                           # duplates not alllowed
    "brand": "Audi",
    "year":"2025",
    "year":"2029",
    "model":"wes",
    "colors": ["red", "white", "blue"]
}
print(car)
print(len(car))

car ={
    "brand": "Audi",
    "year":"2025",
    "year":"2025",
    "model":"wes"
}
x = car.values()            #keys
print('values' ,x)
from itertools import zip_longest


x =[1, 2, 3, 4, 5, 6, 7]
y =[8, 9, 10]
z = list(zip_longest(x, y))
print(z)


car ={
    "brand": "Audi",
    "year":"2025",
    "year":"2025",
    "model":"wes"
}
print(car.keys())
car['color']="red"
print(car)

car ={
    "brand": "Audi",
    "year":"2025",
    "model":"wes"
}
print(car.values())

car ={
    "brand": "Audi",
    "year":"2025",
    "year":"2025",
    "model":"wes"
}
x = car.items()
print(x)

name ={
    "vipul":"red",
    "viraj":"Yellow",
    "vaibhav":"blue",
}
x =name.items()
print(x)
name["Sakshi"]='violet'
print(name)

name ={
    "vipul":"red",
    "viraj":"Yellow",
    "vaibhav":"blue",
}
x =name.update({'year':'2021'})
print(name)

name ={
    "vipul":"red",
    "viraj":"Yellow",
    "vaibhav":"blue",
}
x =name.pop("vaibhav")
print(x)


name ={
    "vipul":"red",
    "viraj":"Yellow",
    "vaibhav":"blue",
}
x =name.pop("vaibhav")
print(name)

#looping In dict..
name ={
    "vipul":"red",
    "viraj":"Yellow",
    "vaibhav":"blue",
}
for x in name :
    print(x)

name ={
    "vipul":"red",
    "viraj":"Yellow",
    "vaibhav":"blue",
}
for x in name.values() :
    print(x)

name ={
    "vipul":"red",
    "viraj":"Yellow",
    "vaibhav":"blue",
}
for x in name.keys():
    print(x)

name ={
    "vipul":"red",
    "viraj":"Yellow",
    "vaibhav":"blue",
}
for x in name.items():
    print(x)

word_freq = {'is': [1, 3, 4, 8, 10],
             'at': [3, 10, 15, 7, 9],
             'test': [5, 3, 7, 8, 1],
             'this': [2, 3, 5, 6, 11],
             'why': [10, 3, 9, 8, 12]}
# Get multiple values of a key as list
value_list = word_freq['at']
print('Values of key "at" are:')
print(value_list)

word_freq = {'is': [1, 3, 4, 8, 10],
             'at': [3, 10, 15, 7, 9],
             'test': [5, 3, 7, 8, 1],
             'this': [2, 3, 5, 6, 11],
             'why': [10, 3, 9, 8, 12]}
# Append multiple values for existing key 'at'
#word_freq = add_values_in_dict(word_freq, 'at', [20, 21, 22])
print('Contents of the dictionary: ')
print(word_freq)


#  {key:value for vars in iterable} Dictionary Comprehension syntax
#Search for value in the dictionary with multiple values for a key
word_freq = {'is': [1, 3, 4, 8, 10],
             'at': [3, 10, 15, 7, 9],
             'test': [5, 3, 7, 8, 1],
             'this': [2, 3, 5, 6, 11],
             'why': [10, 3, 9, 8, 12]}
# Check if a value exist in dictionary with multiple value
value = 10
# Get list of keys that contains the given value
list_of_keys = [key for key, values in word_freq.items() if value in values]
'''if list_of_keys:
    print(list_of_keys)
else:
    print('Value does not exist in the dictionary')'''
print(list_of_keys)

#Convert all keys of dictionary to list using list()
word_freq = {
    "Hello": 56,
    "at": 23,
    "test": 43,
    "this": 78,
    "why": 89,
    "Hi": 51,
    "How": 79
}
# Convert all keys of dictionary to list
list_of_keys = list(word_freq)
print(list_of_keys)


#list to dict
fruits = ["Apple", "Pear", "Peach", "Banana"]

fruit_dictionary = dict.fromkeys(fruits, "In stock")

print(fruit_dictionary)

#Convert all keys of dictionary to list using List Comprehension
word_freq = {
    "Hello": 56,
    "at": 23,
    "test": 43,
    "this": 78,
    "why": 89,
    "Hi": 51,
    "How": 79
}
# List of all keys of a dictionary
list_of_keys = [key for key, value in word_freq.items()]
print(list_of_keys)
#items
word_freq = {
    'Hello' : 56,
    'at'    : 23,
    'test'  : 43,
    'This'  : 78,
    'Why'   : 11
}
# Iterate over all keys of dictionary
for key, value in word_freq.items():
    print(key)
#Convert specific keys of dictionary to list
word_freq = {
    "Hello": 56,
    "at": 23,
    "test": 43,
    "this": 78,
    "why": 89,
    "Hi": 51,
    "How": 79
}
# Convert dictionary keys to list where value is greater than 50
selected_keys =[key for key, value in word_freq.items()if value > 50]

#Get first key from a dictionary using keys() method
word_freq = {
    'Hello': 56,
    "at": 23,
    'test': 43,
    'This': 78,
    'Why': 11
}
# Get the first key in a dictionary
first_key = list(word_freq.keys())[0]
second_key =list(word_freq.keys())[1]
print('First Key of dictionary:')
print(first_key)
print('sec Key of dictionary:')
print(second_key)

#Get first N keys from a Dictionary in Python
#To select first N keys from a dictionary, convert the keys of a dictionary to a list and
#then select first N entries from that.
# For example, let’s see how to select first 3 keys from a dictionary,

word_freq = {
    'Hello': 56,
    "at": 23,
    'test': 43,
    'This': 78,
    'Why': 11
}
# get list of first 3 keys from the dictionary
#n = 3
x = list(word_freq.keys())[:-1]
#print(f'First {n} keys in the dictionary:')
print(x)

#Python: Loop / Iterate over all keys of Dictionary
#loop using
word_freq = {
    'Hello' : 56,
    'at'    : 23,
    'test'  : 43,
    'This'  : 78,
    'Why'   : 11
}
# Iterate over all keys of dictionary
for key in word_freq:
    print(key)

#keys
word_freq = {
    'Hello' : 56,
    'at'    : 23,
    'test'  : 43,
    'This'  : 78,
    'Why'   : 11
}
# Iterate over all keys of dictionary
for key in word_freq.keys():
    print(key)



#Iterate over a python dictionary sorted by key using sorted()
#Iterate over dictionary sorted by key in ascending order
word_freq = {
    'Hello' : 56,
    'At'    : 23,
    'Test'  : 43,
    'Why'   : 11,
    'This'  : 78,
}
# Iterate over a dictionary sorted by key in ascending order
for key in sorted(word_freq):
    print(key, ' :: ', word_freq[key])


word_freq = {
    'Hello' : 56,
    'At'    : 23,
    'Test'  : 43,
    'Why'   : 11,
    'This'  : 78,
}
# Iterate over a dictionary sorted by key in descending order
for key in sorted(word_freq, reverse=True):
    print(key, ' :: ', word_freq[key])


#using items()
word_freq = {
    'Hello' : 56,
    'At'    : 23,
    'Test'  : 43,
    'Why'   : 11,
    'This'  : 78,
}
# Iterate over a dictionary sorted by key
for key, value in sorted(word_freq.items()):
    print(key, ' :: ', value)

#reverse
word_freq = {
    'Hello' : 56,
    'At'    : 23,
    'Test'  : 43,
    'Why'   : 11,
    'This'  : 78,
}
# Iterate over a dictionary sorted by key
for key, value in sorted(word_freq.items(), reverse=True):
    print(key, ' :: ', value)


#Find a key with maximum value in Dictionary
sampleDict = {  'Ritika': 5, 'Sam': 27, 'John' : 10 , 'Sachin' : 14, 'Mark' : 19 }
# Find Key with Max Value
itemMaxValue = max(sampleDict.items(), key=lambda x : x[1])
print('Max value in Dict: ', itemMaxValue[1])
print('Key With Max value in Dict: ', itemMaxValue[0])


#Find all keys with maximum value in Dictionary
#Suppose we have a dictionary in which multiple keys have maximum value i.e.

# Create a dictionary of string and int
sampleDict = {'Ritika': 5, 'Sam': 27, 'John': 12, 'Sachin': 14, 'Mark': 19, 'Shaun' : 27}
itemMaxValue = max(sampleDict.items(), key=lambda x: x[1])
print('Maximum Value in Dictionary : ', itemMaxValue[1])
listOfKeys = list()

# Iterate over all the items in dictionary to find keys with max value
for key, value in sampleDict.items():
    if value == itemMaxValue[1]:
        listOfKeys.append(key)
print('Keys with maximum Value in Dictionary : ', listOfKeys)
# Filter dictionary by keeping elements whose keys are divisible by 2
#filter by keys
dictOfNames = {
   7 : 'sam',
   8: 'john',
   9: 'mathew',
   10: 'riti',
   11 : 'aadi',
   12 : 'sachin'
}
newDict = dict(filter(lambda elem: elem[0] % 2 == 0, dictOfNames.items()))
print('Filtered Dictionary : ')
print(newDict)


#filter by values
# Filter dictionary by keeping elements whose values are string of length 6
dictOfNames = {
   7 : 'sam',
   8: 'john',
   9: 'mathew',
   10: 'riti',
   11 : 'aadi',
   12 : 'sachin'
}
newDict = dict(filter(lambda elem: len(elem[1]) == 6,dictOfNames.items()))
print('Filtered Dictionary : ')
print(newDict)

#Filter a Dictionary by keys in Python using dict comprehension
#Let’s filter items in dictionary whose keys are even i.e. divisible by 2 using dict comprehension ,

# Filter dictionary by keeping elements whose keys are divisible by 2
dictOfNames = {
   7 : 'sam',
   8: 'john',
   9: 'mathew',
   10: 'riti',
   11 : 'aadi',
   12 : 'sachin'
}
newDict = { key:value for (key,value) in dictOfNames.items() if key % 2 == 0}

print('Filtered Dictionary : ')
print(newDict)



#Filter a Dictionary by values in Python using dict comprehension
#Let’s filter items in dictionary whose values are string of length 6 by using dict comprehension,

# Filter dictionary by keeping elements whose values are string of length 6
newDict = {key: value for (key, value) in dictOfNames.items() if len(value) == 6 }
print('Filtered Dictionary : ')
print(newDict)


#Convert a List to Dictionary with same values

listOfStr = ["hello", "at" , "test" , "this" , "here" , "now" ]

#Converting a list to dictionary with list elements as keys in dictionary
#All keys will have same value

dictOfWords = { i : 5 for i in listOfStr }
print(dictOfWords)

listOfStr = ["hello", "at" , "test" , "this" , "here" , "now" ]


#Converting a list to dictionary with list elements as values in dictionary
#and keys are enumerated index starting from 0 i.e. index position of element in list
dictOfWords = { i : listOfStr[i] for i in range(0, len(listOfStr) ) }
print(dictOfWords)

#Convert two lists to a dictionary
# List of strings
listOfStr = ["hello", "at", "test", "this", "here", "now"]

# List of ints
listOfInt = [56, 23, 43, 97, 43, 102]

zipbObj = zip(listOfStr, listOfInt)
# Create a dictionary from zip object
dictOfWords = dict(zipbObj)
print(dictOfWords)

#Convert a list of tuples to dictionary
listofTuples = [("Riti" , 11), ("Aadi" , 12), ("Sam" , 13),("John" , 22),("Lucy" , 90)]
studentsDict = dict(listofTuples)
print(studentsDict)

wordFreqDic = {
    "Hello": 56,
    "at" : 23 ,
    "test" : 43,
    "this" : 2,
    "here" : 23,
    "city" : 2,
    }
print(wordFreqDic.values())
#Python : How to copy a dictionary | Shallow Copy vs Deep Copy this pointer

#merge two dict..
dict1 = {  'Ritika': 5, 'Sam': 7, 'John' : 10 }
# Create second dictionary
dict2 = {'Aadi': 8,'Sam': 20,'Mark' : 11 }
dict1.update(dict2)
print('Updated dictionary 1 :')
print(dict1)



#Merge two or more Dictionaries using **kwargs
# Create first dictionary
dict1 = {  'Ritika': 5, 'Sam': 7, 'John' : 10 }
# Create second dictionary
dict2 = {'Aadi': 8,'Sam': 20,'Mark' : 11 }
dict3 = {'Mark': 18,'Rose': 22,'Wong' : 22 }
dict4 = {**dict1 , **dict2,**dict3}
print('Dictionary 4 :')
print(dict4)

word_freq = {
    "Hello": 56,
    "at": 23,
    "test": 43,
    "this": 78,
    "why": 89,
    "Hi": 51,
    "How": 79
}
# Convert all keys of dictionary to list
list_of_keys = list(word_freq)
print(list_of_keys)



#Check if a value exists in python dictionary using for loop
def check_value_exist(test_dict, value):
    do_exist = False
    for key, val in test_dict.items():
        if val == value:
            do_exist = True
    return do_exist
value = 43
# Iterate over all key, value pairs in dict and check if value exist
if check_value_exist(word_freq, value):
    print(f"Yes, Value: '{value}' exists in dictionary")
else:
    print(f"No, Value: '{value}' does not exists in dictionary")

#Check if a value exists in a dictionary using any() and List comprehension
# Check if key exist in dictionary using any()
if any([True for k,v in word_freq.items() if v == value]):
    print(f"Yes, Value: '{value}' exists in dictionary")
else:
    print(f"No, Value: '{value}' does not exists in dictionary")

#Convert dictionary to list of tuples/ pairs
#using items
word_freq = {
    "Hello": 56,
    "at": 23,
    "test": 43,
    "this": 78,
    "why": 89,
    "Hi": 51,
    "How": 79
}
# Convert all key-value pairs of dict to list of tuples
list_of_tuples = list(word_freq.items())
print(list_of_tuples)
#Use zip() to convert all pairs of dictionary to list of tuples
word_freq = {
    "Hello": 56,
    "at": 23,
    "test": 43,
    "this": 78,
    "why": 89,
    "Hi": 51,
    "How": 79
}
# Convert all key-value pairs of dict to list of tuples
list_of_tuples = list(zip(word_freq.keys(), word_freq.values()))
print(list_of_tuples)

#Use List comprehension to convert all pairs of dictionary to list of tuples
# Dictionary of string and int
word_freq = {
    "Hello": 56,
    "at": 23,
    "test": 43,
    "this": 78,
    "why": 89,
    "Hi": 51,
    "How": 79
}
# Convert all key-value pairs of dict to list of tuples
list_of_tuples = [(key, value) for key, value in word_freq.items()]
print(list_of_tuples)

#Convert selected pairs of dict to list of tuples in Python
word_freq = {
    "Hello": 56,
    "at": 23,
    "test": 43,
    "this": 78,
    "why": 89,
    "Hi": 51,
    "How": 79
}
# Select pairs from dictionary whose value is greater than 50
# Convert these pairs to list of tuples
list_of_tuples = [(key, value)for key, value in word_freq.items() if value > 50]
print(list_of_tuples)

#Find duplicates in a list with frequency count & index positions
#listOfElems = ['Hello', 'Ok', 'is', 'Ok', 'test', 'this', 'is', 'a', 'test']

#Convert values of dictionary to list using List Comprehension
word_freq = {
    "Hello": 56,
    "at": 23,
    "test": 43,
    "this": 78,
    "why": 89,
    "Hi": 51,
    "How": 79
}
# Convert all values in dictionary to a list
list_of_values = [value for key, value in word_freq.items()]
print(list_of_values)

#specific values
word_freq = {
    "Hello": 56,
    "at": 23,
    "test": 43,
    "this": 78,
    "why": 89,
    "Hi": 51,
    "How": 79
}
# Convert dictionary values to list where key
# is a string of length greater than 4
selected_values = [value for key, value in word_freq.items() if len(key) >= 4]
print(selected_values)

# Iterate over all the items in dictionary to find keys with max value
for key, value in sampleDict.items():
    if value == itemMaxValue[1]:
        listOfKeys.append(key)
print('Keys with maximum Value in Dictionary : ', listOfKeys)
#dictionery comprehension #*** dict. comhrehension template
#dict_variable = {key:value for (key,value) in dictonary.items()} ///values or keys
dict1 = {'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5}
dict1_keys = {k*2:v for (k,v) in dict1.items()}
# Double each value in the dictionary
double_dict1 = {k:v*2 for (k,v) in dict1.items()}
print(double_dict1)
print(dict1_keys)

#Consider the following problem, where you want to create a new dictionary
# where the key is a number divisible by 2 in a range of 0-10 and it's value is the square of the number.
numbers = range(10)
#new_dict_for = {}

# Use dictionary comprehension
new_dict_comp = {n:n**2 for n in numbers if n%2 == 0}
print(new_dict_comp)


dict1 = {'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5}

# Check for items greater than 2
dict1_cond = {k:v for (k,v) in dict1.items() if v>2}

print(dict1_cond)

#multiple if conditions
dict1_doubleCond = {k:v for (k,v) in dict1.items() if v>2 if v%2 == 0}
print(dict1_doubleCond)

dict1 = {'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5, 'f':6}
dict1_tripleCond = {k:v for (k,v) in dict1.items() if v>2 if v%2 == 0 if v%3 == 0}
print(dict1_tripleCond)

#If-Else Conditions

dict1 = {'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5, 'f':6}

# Identify odd and even entries
dict1_tripleCond = {k:('even' if v%2==0 else 'odd') for (k,v) in dict1.items()}
print(dict1_tripleCond)

#Nested Dictionary Comprehension
nested_dict = {'first':{'a':1}, 'second':{'b':2}}
float_dict = {outer_k: {float(inner_v) for (inner_k, inner_v) in outer_v.items()} for (outer_k, outer_v) in nested_dict.items()}
print(float_dict)

d1={'color','shape','fruit'}
d2={'red','circle','apple'}
d3={k:v for (k,v) in zip(d1,d2)} #zip
print (d3)
#List commprehension
#      [expression for item in iterable if conditional]

#List comprehension vs for loop.
# By using List Comprehension, it is more concise and readable comparing to for loop.
#Using List Comprehension
l2=[i*i for i in range(1,11)]
print (l2) #Output: [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]


# Using for loop
l1=[]
for i in range(1,11):
    a=i*i
    l1.append(a)
print (l1)     #Output:[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]




# Python code to convert string to list
def Convert(string):
	li = list(string.split("-"))
	return li

# Driver code
str1 = "Geeks-for-Geeks"
print(Convert(str1))

# Python code to convert string to list

def Convert(string):
	li = list(string.split(" "))
	return li

# Driver code
str1 = "Geeks for Geeks"
print(Convert(str1))


# Python program to convert a list
# to string using join() function

# Function to convert
def listToString(s):
    # initialize an empty string
    str1 = " "

    # return string
    return (str1.join(s))


# Driver code
s = ['Geeks', 'for', 'Geeks']
print(listToString(s))

# Python program to convert a list
# to string using list comprehension

s = ['I', 'want', 4, 'apples', 'and', 18, 'bananas']

# using list comprehension
listToStr = ' '.join([str(elem) for elem in s])



# Python program to sort a list of
# tuples by the second Item using sorted()

# Function to sort the list by second item of tuple
def Sort_Tuple(tup):

	# reverse = None (Sorts in Ascending order)
	# key is set to sort using second element of
	# sublist lambda has been used
	return(sorted(tup, key = lambda x: x[1]))

# Driver Code
tup = [('rishav', 10), ('akash', 5), ('ram', 20), ('gaurav', 15)]

# printing the sorted list of tuples
print(Sort_Tuple(tup))

# Python code to sort list of tuple based on sum of element in tuple.

# Input list initialisation
Input = [(4, 5), (2, 3), (6, 7), (2, 8)]

print("The original list of tuple is ")
print(Input)

# Passing lambda as key to sort list of tuple
print("\nThe answer is")
print(sorted(Input, key = lambda x:x[0] + x[1]))


# Python program to sort a list of
# tuples using sort()

# Function to sort the list,,alphabetically
def SortTuple(tup):
    # reverse = None (Sorts in Ascending order)
    # key is set to sort using first element of
    # sublist lambda has been used
    tup.sort(key=lambda x: x[0])
    return tup
# Driver's code
tup = [("Amana", 28), ("Zenat", 30), ("Abhishek", 29), ("Nikhil", 21), ("B", "C")]

print(SortTuple(tup))


#Sort list of tuples by specific ordering
# Python3 code to demonstrate
# sort list of tuples according to second
# using sorted() + index() + lambda

# initializing list of tuples
test_list = [('a', 2), ('c', 3), ('d', 4)]

# initializing sort order
sort_order = [4, 2, 3]

# printing the original list
print ("The original list is : " + str(test_list))

# printing sort order list
print ("The sort order list is : " + str(sort_order))

# using sorted() + index() + lambda
# sort list of tuples according to second
res = list(sorted(test_list,key = lambda i: sort_order.index(i[1])))

# printing result
print ("The list after appropriate sorting : " + str(res))

#Sort Tuples in Increasing Order by any
# Python code to sort a list of tuples
# according to given key.

# get the last key.
def last(n):
	return n[m]

# function to sort the tuple
def sort(tuples):

	# We pass used defined function last
	# as a parameter.
	return sorted(tuples, key = last)

# driver code
a = [(23, 45, 20), (25, 44, 39), (89, 40, 23)]
m = 2
print("Sorted:"),
print(sort(a))

def sort(tuples):

	# We pass used defined function last
	# as a parameter.
	return sorted(tuples, key = last)

# driver code
a = [(23, 45, 20), (25, 44, 39), (89, 40, 23)]
m =1
print("Sorted:"),
print(sort(a))

nums=[1,2,3,4]
my_list=[(letter,nums) for letter in 'abcd' for nums in range(4)]
print(my_list)

nums=[1,2,3,4]
my_list=[(letter,nums) for letter in 'abcd' for nums in range(1,4)]
print(my_list)

names=['vipul','vaibhav','viraj']
cars =['Audi','Bmw','range rover']
my_dict ={names:cars for names,cars in zip(names,cars)}
print(my_dict)

x = isinstance(5, int)
print(x)

# Python program to print even Numbers in a List

# list of numbers
list1 = [10, 21, 4, 45, 66, 93]

# using list comprehension
even_nos = [num for num in list1 if num % 2 == 0]

print("Even numbers in the list: ", even_nos)




# Python program to print Even Numbers in a List

# list of numbers
list1 = [10, 21, 4, 45, 66, 93, 11]


# we can also print even no's using lambda exp.
even_nos = list(filter(lambda x: (x % 2 == 0), list1))

print(even_nos)





list = ['1','2','3','4']
print(list.pop())

list=[10,20,30]
list.append("durga")
print(list)

list = [10, 20, 30]
list.remove(20)
print(list)

list = [10, 20, 30]
list.copy()
print(list)

list = [10, 20, 30]
list2 =[11,22,33,4]
list.extend(list2)
print(list)


fruits = ['apple', 'banana', 'cherry']

x = fruits.index("cherry")
print(x)

fruits = ['apple', 'banana', 'cherry']

x = fruits.remove('banana')
print(fruits)

test = "I am learning Python."
print(test.split())


item = {n: n*2 for n in range(10)}
newdict = item.copy()
print(newdict)



# Python3 implementation to
# arrange odd and even numbers
##Glpbant
def arrangeOddAndEven(arr, n):
    oddInd = 1
    evenInd = 0
    while (True):

        while (evenInd < n and arr[evenInd] % 2 == 0):
            evenInd += 2

        while (oddInd < n and arr[oddInd] % 2 == 1):
            oddInd += 2

        if (evenInd < n and oddInd < n):
            temp = arr[evenInd]
            arr[evenInd] = arr[oddInd]
            arr[oddInd] = temp;

        else:
            break


# function to print the array
def printArray(arr, n):
    for i in range(0, n):
        print(arr[i], "", end="")


# Driver function
def main():
    arr = [3, 6, 12, 1, 5, 8]
    n = 6

    print("Original Array: ", end="")
    printArray(arr, n)

    arrangeOddAndEven(arr, n)

    print("\nModified Array: ", end="")
    printArray(arr, n)


if __name__ == '__main__':
    main()
# This code is contributed by 29AjayKumar


#bit01
list1=[1,2]
list2=[3,4]
res=[[i,j] for i in list1 for j in list2]
print(res)

d1={i:i**2 for i in range(10)}
print(d1)






ages = {
"Owen": 25,
"Jhon": 25,
"Pepe": 15,
}
res= dict([(value, key) for key, value in ages.items()])
print(res)

#output = ['My', 'name', 'is', 'parth']

a = ["M","na","i","par"]
b = ["y","me","s","th"]
res=[i+j for i,j in zip(a,b)]
print(res)



s = "i like this program very much"
I1=s.split()
I=[]
i=0
while i<len(I1):
    I.append(I1[i][::-1])
    i=i+1
    outpit=" ".join(I)
print(outpit)


str1='a=2 ,b=23,name=prakash'
dict1=dict(map(lambda x:x.split('='),str1.split(',')))
print("dict will be :",dict1)


s='aaaabbbbccz'
output=''
previous=s[0]
c=1
i=1
while i<len(s):
    if s[i]==previous:
        c=c+1
    else:
        output=output+str(c)+previous
        previous=s[i]
        c=1
    if i ==len(s)-1:
        output=output+str(c)+previous
    i=i+1
print(output)






#reverse a word
s="vipul likes stock market"
l=s.split()
l1=l[::-1]
output=" ".join(l1)
print(output)

s="Easebuzz  "
print(s[::-1])


#reverse internal content of each word
s="vipul deshmukh"
I1=s.split()
I=[]
i=0
while i<len(I1):
    I.append(I1[i][::-1])
    i=i+1
    output=" ".join(I)
print(output)


# Python 3 program to print
# diagonal star patterns

def pattern(n):
    # Loop denoting rows
    for i in range(0, n):

        # Loop denoting columns
        for j in range(0, n):

            # Checking boundary conditions and main
            # diagonal and secondary diagonal conditions
            if (i == 0 or j == 0 or i == j
                    or i == n - 1 or j == n - 1
                    or i + j == n - 1):
                print("*", end="")
            else:
                print(" ", end="")             ##  space

        print("")


# Driver code
# n denotes size which should be odd
n = 7

# Function calling
pattern(n)

# This code is contributed by Nikita Tiwari.

n=5
for i in range(n):
    for j in range(n):
        print("*",end=" ")
    print()



n=5
for i in range(n):
    for j in range(i+1):
        print("*",end=" ")
    print()



n=5
for i in range(n):
    for j in range(i,n):
        print("*",end=" ")
    print()

def factorial(n):
    return 1 if (n==1 or n==0) else n*factorial(n-1)
num=10
print(factorial(num))


n=5
for i in range(n):
    for j in range(n):
        print("*",end="")

    print()

n=5
for i in range(n):
    for j in range(i+1):
        print("*",end="")

    print()


n=5
for i in range(n):
    for j in range(i+1,n):
        print("&",end="")

    print()


n=5
for i in range(n):
    for j in range(n,i+1):
        print("#",end="")

    print()





def prime_num(start,end):
    for n in range(start,end):
        if n>1:
            for i in range(2, n // 2 + 1):
                if n % i == 0:
                    break
            else:
                print(n)

prime_num(1,10)



def prime(n):
    for i in range(1,n):                  ##(1,n)
        for j in range(2,i//2):        #(i//2)
            if i%j==0:
                break

        else:
            print(i)      #i

prime(20)

import time
def prime(n):
    t1=time.time()
    for i in range(1,n):         ##(1,n)
        for j in range(2,i//2):
            if i%j==0:
                break

        else:
            print(i)
    print(time.time()-t1)

prime(20)

my_tuple_1 = (11, 14, 0, 78, 33, 11)
my_tuple_2 = (10, 78, 0, 56, 8, 34)

print("The first tuple is : ")
print(my_tuple_1)
print("The second tuple is : ")
print(my_tuple_2)

my_result = my_tuple_1 + my_tuple_2

print("The tuple after concatenation is : " )
print(my_result)



def findDuplicates(items):
    """ This function returns dict of duplicates items in Iterable
        and how much times it gets repeated in key value pair"""
    result = {}
    item = sorted(items)
    for i in item:
        if item.count(i) > 1:
            result.update({i: items.count(i)})
    return result


print(findDuplicates([1, 2, 3, 4, 3, 4, 2, 7, 4, 7, 8]))
# output will be {2: 2, 3: 2, 4: 3, 7: 2}

s= "one two three four five six"
I1=s.split()
I=[]
i=0
while i<len(I1):
    if i%2==0:            #if it is a even index
        I.append(I1[i])   ##if it presennt at even index dont replect changes

    else:
        I.append(I1[i][::-1])   #odd index
    i=i+1
    output=" ".join(I)
print(output)


s="durgasoft"
i=0
print("even index xhr")
while i<len(s):
    print(s[i])
    i=i+2


s="durgasoft"
i=1
print("odd index xhr")
while i<len(s):
    print(s[i])
    i=i+2


s="durgasoft"
print("even index",s[::2])

s="durgasoft"
print("odd index",s[1::2])


# initializing string
test_str = "easebuzz"

# initializing Interval
K = 2

# Reverse Interval Slicing String     /////IMP
# Using String Slicing 1
res = test_str[::K][::-1]
print(res)



s="Pushpak PAtil"
res=" ".join(map(lambda s:s[:-1]+s[-1].upper(),s.title().split()))
print(res)

s="Pushpak Patil"
print(s[::-1])

s="one two three four five six"
I1=s.split()
i=0
I=[]
while i<len(I1):
    if i%2==0:
        I.append(I1[i])

    else:
        I.append(I1[i][::-1])

    i=i+1

    output=" ".join(I)
print(output)


s="wwwaaaaxxcc"
c=1
i=1
previous=s[i]
output=""
while i<len(s):
    if s[i]==previous:
        c=c+1

    else:
        output=output+str(c)+previous
        previous=s[i]
        c=1

    if i==len(s)-1:
        output=output+str(c)+previous


    i=i+1

print(output)


s="Pushpak Patil"
I1=s.split()
i=0
I=[]
while i<len(I1):
    I.append(I1[i][::-1])
    i=i+1
    output=" ".join(I)
print(output)


from abc import ABC, abstractmethod


class Car(ABC):
	def mileage(self):
		pass


class Tesla(Car):
	def mileage(self):
		print("The mileage is 30kmph")


class Suzuki(Car):
	def mileage(self):
		print("The mileage is 25kmph ")


class Duster(Car):
	def mileage(self):
		print("The mileage is 24kmph ")


class Renault(Car):
	def mileage(self):
		print("The mileage is 27kmph ")

# Driver code

t = Tesla()
t.mileage()

r = Renault()
r.mileage()

s = Suzuki()
s.mileage()
d = Duster()
d.mileage()

##Encapsulation
class Person:
    def __init__(self, name, age=0):
        self.name = name
        self.age = age

    def display(self):
        print(self.name)
        print(self.age)

person = Person('Dev', 30)
#accessing using class method
person.display()
#accessing directly from outside
print(person.name)
print(person.age)


s="mindtree"
k=2
res=s[::k][::-1]
print(res)

dictionary = {"key_1": "value_1", "key_1": "value_2", "key_2": "value_2"}
print(dictionary) # {'key_1': 'value_2', 'key_2': 'value_2'}


dictionary = {"key_1": "key_1"}
print(dictionary) # {'key_1': 'value_2', 'key_2': 'value_2'}


####OOP

def decor(func):
    def sumofsq(x, y):
        return func(x ** 2, y ** 2)

    return sumofsq


def addtwono(a, b):
    c = a + b
    return c


object = decor(addtwono)
c = object(4, 5)
print(c)

test_list1 = ["Geeksfor", "i", "be"]
test_list2 = ['Geeks', 's', 'st']

res = [i + j for i, j in zip(test_list1, test_list2)]
print(res)

str1 = 'a=2 ,b=23,name=prakash'
dict1 = dict(map(lambda x: x.split('='), str1.split(',')))
print("dict will be :", dict1)


def funargd(*args):
    for i in args:
        print(i)


vip = ["vipul", "yash", "Pushpak", "sakshi"]  # all the varible pass to function  ie args
funargd(*vip)


def funargs(*args):
    print(args[0])  # goes as tuple


vip = ["vipul", "yash", "Pushpak"]  # all the varible pass to function
funargs(*vip)


def funargd(*args):
    for item in args:
        print(item)


vip = ["vipul", "yash", "Pushpak", "sakshi"]  # all the varible pass to function  ie args
funargd(*vip)


def myFun(arg1, **kwargs):
    for key, value in kwargs.items():
        print("%s == %s" % (key, value))


# Driver code
myFun("Hi", first='Geeks', mid='for', last='Geeks')

from abc import ABC, abstractmethod


class Car(ABC):
    def mileage(self):
        pass


class Tesla(Car):
    def mileage(self):
        print("The mileage is 30kmph")


t = Tesla()
t.mileage()


# decorator
def decor(func):
    def sumofsq(x, y):
        return func(x ** 2, y ** 2)

    return sumofsq


@decor
def addtwono(a, b):
    c = a + b
    return c


c = addtwono(4, 5)
print("add", c)


def decor(func):
    def sumofsq(x, y):
        return func(x ** 2, y ** 2)

    return sumofsq


def addtwono(a, b):
    c = a + b
    return c


object = decor(addtwono)
c = object(4, 5)
print(c)


def fibonacciGenerator():
    a = 0
    b = 1
    while (True):
        yield b
        a, b = b, a + b


obj = fibonacciGenerator()

print(next(obj))
print(next(obj))
print(next(obj))
print(next(obj))
print(next(obj))
print(next(obj))

print(next(obj))
print(next(obj))
print(next(obj))
print(next(obj))
print(next(obj))
print(next(obj))

print(next(obj))
print(next(obj))
print(next(obj))
print(next(obj))
print(next(obj))
print(next(obj))


# Python program to demonstrate single inheritance
# Base class
class Parent:
    def func1(self):
        print("This function is in parent class.")


# Derived class
class Child(Parent):
    def func2(self):
        print("This function is in child class.")


# Driver's code
object = Child()  # in this way  we can access the child class using parenthesis
# when inheritance occurs parentclass all members inherit to child class,
# so by using object of son class ,we access the elemtnts of parent class
object.func1()
object.func2()


# Multiple Inheritance using two classes:
class Father():
    def Driving(self):
        print("Father Enjoys Driving")


class Mother():
    def Cooking(self):
        print("Mother Enjoys Cooking")


class Child(Father, Mother):
    def Playing(self):
        print("Child Loves Playing")


c = Child()
c.Driving()
c.Cooking()
c.Playing()


###MRO
class Father():  # 3  left walled called ie object>>no constructor in the object goes to right hand side constructor>>mother
    def __init__(self):
        super().__init__()
        print("Father class construcor>>>")  # 6

    def Driving(self):
        print("Father Enjoys Driving")


class Mother():
    def __init__(self):  ##  4
        super().__init__()
        print("Mother class construcor>>>")  ##5

    def Cooking(self):
        print("Mother Enjoys Cooking")


class Child(Father, Mother):
    def __init__(
            self):  # 2 child class is called ,check the mro represent left to right, #oncce visited not visiste again
        super().__init__()  # called to left wala parent ie.Father is called
        print("Son class construcor>>>")  # 7

    def Playing(self):
        print("Child Loves Playing")


s = Child()  # 1 object is called


# multilevel inheritance
class Father():
    def showF(self):
        print("father method is called")


class Son(Father):
    def showS(self):
        print("Son  method is called")


class Grandson(Son):
    def showG(self):
        print("Grandson method is called")


g = Grandson()
g.showG()  # by using this object you can access the all methods
g.showF()
g.showF()


#  #multilevel inheritance  19/25
class Father():
    def __init__(self):  ##constructer
        print("father class constructor")

    def showF(self):
        print("father method is called")


class Son(Father):
    def __init__(self):  # 4>>
        super().__init__()  # calling father class constructer
        print("son class constror")

    def showS(self):
        print("Son  method is called")


class Grandson(Son):
    def __init__(self):  # 2.>>
        super().__init__()  # 3>>#calling son class constructer (parent class constructor called,controlled passed to step 4)
        print("Grandson class constructer")

    def showG(self):
        print("Grandson method is called")


g = Grandson()  # 1>object is created grandson is called

res = {n for n in range(15) if n % 2 == 0 and n % 3 == 0}
print(res)

my_list = [1, 5, 3, 6, 3, 5, 6, 1]
res = [n for n in my_list if n % 2 == 0]
print(res)

#####remove duplicates
# my_list=[1,2,3,4,5,2,3,7,1,2]
# new_list=list(set(my_list))
# print(new_list)

my_list = [1, 2, 3, 4, 5, 2, 3, 7, 1, 2]
new_list = []
for i in my_list:
    if i not in new_list:
        new_list.append(i)
print(new_list)


# args
# Python program to illustrate
# *args for variable number of arguments

def funargs(*args):
    print(args[0])  # goes as tuple


vip = ["vipul", "yash", "Pushpak"]  # all the varible pass to function
funargs(*vip)


def funargd(*args):
    for item in args:
        print(item)


vip = ["vipul", "yash", "Pushpak", "sakshi"]  # all the varible pass to function  ie args
funargd(*vip)


# kwargs
# Python program to illustrate **kwargs for
# variable number of keyword arguments with
# one extra argument.

def myFun(arg1, **kwargs):
    for key, value in kwargs.items():
        print("%s == %s" % (key, value))


# Driver code
myFun("Hi", first='Geeks', mid='for', last='Geeks')


# Python3 implementation to
# arrange odd and even numbers

def arrangeOddAndEven(arr, n):
    oddInd = 1
    evenInd = 0
    while (True):

        while (evenInd < n and arr[evenInd] % 2 == 0):
            evenInd += 2

        while (oddInd < n and arr[oddInd] % 2 == 1):
            oddInd += 2

        if (evenInd < n and oddInd < n):
            temp = arr[evenInd]
            arr[evenInd] = arr[oddInd]
            arr[oddInd] = temp;

        else:
            break


# function to print the array
def printArray(arr, n):
    for i in range(0, n):
        print(arr[i], "", end="")


# Driver function
def main():
    arr = [3, 6, 12, 1, 5, 8]
    n = 6

    print("Original Array: ", end="")
    printArray(arr, n)

    arrangeOddAndEven(arr, n)

    print("\nModified Array: ", end="")
    printArray(arr, n)


if __name__ == '__main__':
    main()
# This code is contributed by 29AjayKumar


# -----------------------------------------------------------------------------------


res = [n for n in range(20) if n % 2 == 0 and n % 3 == 0]
print(res)

res = {n for n in range(20) if n % 2 == 0 and n % 3 == 0}
print(res)

# a list contains both even and odd numbers.
seq = [0, 1, 2, 3, 5, 8, 13]

# result contains odd numbers of the list
# result = filter(lambda x: x % 2 != 0, seq)
# print(list(result))

# result contains even numbers of the list
# result = filter(lambda x: x % 2 == 0, seq)
# print(list(result))


# Python code to demonstrate dictionary
# comprehension using if.
newdict = {x: x ** 3 for x in range(10) if x ** 3 and x % 4 == 0}
print(newdict)

s1 = {n * n for n in range(1, 11) if n % 2 == 0}
print(s1)

s1 = {n for n in range(1, 11) if n % 2 == 0}
print(s1)
my_list = [2, 3, 5, 7, 11]

res = {n for n in range(10) if n % 2 == 0}
print(res)

# map function
# numbers1 = [1, 2, 3]
# numbers2 = [4, 5, 6]

# result = map(lambda x, y: x + y, numbers1, numbers2)
# print(list(result))


###iteraor
mystr = "banana"
for x in mystr:
    print(x)

mytuple = ("apple", "banana", "cherry")
for x in mytuple:
    print(x)


# Generator eg..
def simple():
    for i in range(10):
        if i % 2 == 0:
            yield i


for i in simple():
    print(i)

# Generator expression
list = [1, 2, 3]
a = tuple(x ** 3 for x in list)

print(a)


# decorator
def decor1(num):
    def inner():
        b = num()
        multi = b * 5
        return multi

    return inner


def decor(num):
    def inner():
        a = num()
        add = a * 5
        return add

    return inner


def num():
    return 18


num = decor(decor1(num))
print(num())


# Method overloading>>same method but perform different task
# No arguments ,jitney chi pass kareing ussi tarah kam krna chahiye,,,then u can use Method overloading
class Myclass:
    def sum(self, a=None, b=None, c=None):
        if a != None and b != None and c != None:
            s = a + b + c
        elif a != None and b != None:
            s = a + b
        else:
            s = "provide atleast two no"

        return s


object = Myclass()
print(object.sum(10, 20, 30))


class Myclass:
    def sum(self, a=None, b=None, c=None):
        if a != None and b != None and c != None:
            s = a + b + c
        elif a != None and b != None:
            s = a + b
        else:
            s = "provide atleast two no"

        return s


object = Myclass()
print(object.sum(10, 20))


# method overriding
class Add:
    def result(self, x, y):  # 5      x=10,y=20
        print("addtion", x + y)  # 6   >>30


class multi(Add):
    def result(self, a, b):  # 3    a=10,b=20
        super().result(a, b)  # 4 parent class method called
        print("multiplication", a * b)  # 7     10*20


m = multi()  # 1
m.result(10, 20)  # 2


# exception handling
# Program to handle multiple errors with one
# except statement
# Python 3

def fun(a):
    if a < 4:
        # throws ZeroDivisionError for a = 3
        b = a / (a - 3)

    # throws NameError if a >= 4
    print("Value of b = ", b)


try:
    fun(3)
    fun(5)

# note that braces () are necessary here for
# multiple exceptions
except ZeroDivisionError:
    print("ZeroDivisionError Occurred and Handled")
except NameError:
    print("NameError Occurred and Handled")

finally:
    # this block is always executed
    # regardless of exception generation.
    print('This is always executed')


class Myclass:
    def sum(self, a=None, b=None, c=None):
        if a != None and b != None and c != None:
            s = a + b + c

        elif a != None and b != None:
            s = a + b

        else:
            s = "provide at least two no.."


object = Myclass()
print(object.sum(10, 20, 30))


class Myclass:
    def sum(self, a=None, b=None, c=None):
        if a != None and b != None and c != None:
            s = a + b + c
        elif a != None and b != None:
            s = a + b
        else:
            s = "provide atleast two no"

        return s


object = Myclass()
print(object.sum(10, 20, 30))


