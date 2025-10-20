"""
Filename: trivia_game.py
Author: <Cross,Tristan>
Created: <09/19/2025>
Instructor: Holtslander
"""
print("Welcome to the Trivia Game! No Cheating!")
score = 0
correct = 0

q1=input("First Question What is 93 - 25 \n").lower()
if q1 == "68":
   score = score + 2
   correct = correct + 1
else:
   if score >0:
    score = score -1
print(score,correct)

q2=input("Second Question What is our school mascot \n").lower()
if q2 == "eagle":
   score = score + 2
   correct = correct + 1
else:
   if score >0:
    score = score -1
print(score,correct)

q3=input("Question 3, What is our school name? \n").lower()
if q3 == "osbourn":
   score = score + 2
   correct = correct + 1
else:
   if score >0:
    score = score -1
print(score,correct)

q4=input("Question 4, what is 262/2 \n").lower()
if q4 == "131":
   score = score + 2
   correct = correct + 1
else:
   if score >0:
    score = score -1
print(score,correct)

q5=input("Question 5, what class is this? \n").lower()
if q5 == "coding and programming":
   score = score + 2
   correct = correct + 1
else:
   if score >0:
    score = score -1
print(score,correct)

q6=input("Question 6, How many days are in 7 years? \n").lower()
if q6 == "2555":
   score = score + 2
   correct = correct + 1
else:
   if score >0:
    score = score -1
print(score,correct)

q7=input("Question 7, What is 9 + 10 \n").lower()
if q7 == "21":
   score = score + 2
   correct = correct + 1
else:
   if score >0:
    score = score -1
print(score,correct)

q8=input("Question 8, What is it called when you go to a store \n").lower()
if q8 == "shopping":
   score = score + 2
   correct = correct + 1
else:
   if score >0:
    score = score -1
print(score,correct)

q9=input("Question 9, What organ controls your nerves \n").lower()
if q9 == "brain":
   score = score + 2
   correct = correct + 1
else:
   if score >0:
    score = score -1
print(score,correct)

q10=input("What is the longest word? You can use google \n").lower()
if q10 == "pneumonoultramicroscopicsilicovolcanoconiosis":
   score = score + 2
   correct = correct + 1
else:
   if score >0:
    score = score -1
print(score,correct)



