# MATH PHYSICS PROGRAMMING HISTORY POLITICS 
import json
import random
'''30 questions for each one in which we pick up

First of all the subject stage: MATH, PHYSIC, PROGRAMMING, HISTORY AND POLITIC

User will be displayed each question with 4 possible options, but only one is an answer
User has to pick one

Repeat these 10 times

Finally show up the score, display the ones they failed. 

Finally the option to repeat the game, or get out.

In which the quiz consists in 10 questions: 10 which are random taken from the data set and random ordered
at the end of the game show the score, good ones and bad ones

what was the correct answer for each one failing one

'''

print("QUIZ GAME")

'''
# Open the JSON file
with open("data_for_quiz.json", "r") as file:
    data = json.load(file)  # Converts JSON into Python dict
'''

# Access data


'''while True:
    quiz_subjects = ["mathematics", "physics", "programming","history","politics"]
    subject_picked = input("Please select a subject between mathematics, physics, programming, history and politics ")
    subject_data = []
    for subject_item in data["data"]:
        if subject_item == subject_picked:
            subject_data = subject_item
    subject_questions = []
    subject_rng_indexes = []
    while len(subject_item) <= 10:
        rng_n = random.randint(0,29)
        if rng_n not in subject_rng_indexes:
            subject_rng_indexes.append(rng_n)
            subject_item = subject_data[rng_n]
            subject_questions.append(subject_item)




    score_tracking = 0
    user_failed_ = []
    user_good_ones = []
    user_bad_ones = []
    counter = 0
    for question in subject_questions:
        counter+=1
        answer = print(f"{counter}. {question['question']}")
        print(f"A) {question["options"][0]}")
        print(f"B) {question["options"][1]}")
        print(f"C) {question["options"][2]}")
        print(f"D) {question["options"][3]}")
        user_answer_letter = input("Choose the right answer: A, B, C or D ")
        user_answer_number = 0
        if user_answer_letter == "A" or user_answer_letter == "a":
            user_answer_number = 0
        if user_answer_letter == "B" or user_answer_letter == "b":
            user_answer_number = 1
        if user_answer_letter == "C" or user_answer_letter == "c":
            user_answer_number = 2
        if user_answer_letter == "D" or user_answer_letter == "d":
            user_answer_number = 3
        if question["answer"] == question["options"][user_answer_letter]:
            score_tracking+=10
    print(f"It's done, your score is {score_tracking}")

'''

# Open the JSON file
with open("data_for_quiz.json", "r") as file:
    data = json.load(file)  # Converts JSON into Python dict

data = data["data"]
quiz_subjects = ["mathematics", "physics", "programming","history","politics"]
print("Select a subject:\n")
counter = 0
for subject in quiz_subjects:
    counter+=1
    print(f"{counter}. {subject}\n")
selected_subject = input()

'''Select the right data to be displayed'''
data_for_subject = []
for subject in data:
    if subject["subject"] == selected_subject:
        data_for_subject = subject["data"]
        print(data_for_subject)

'''Select the questions'''
random_questions = 0

while random_questions <= 10:
    