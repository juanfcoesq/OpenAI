from openai import OpenAI

openai = OpenAI(api_key="KEY_API")

import random

def get_clue():
    words = ['elephant', 'tiger', 'giraffe', 'kangaroo', 'penguin']
    random_word = random.choice(words)
    prompt = 'Guess the word I am thinking of. Here is a clue: Lives in Africa'
    return prompt, random_word

def check_answer(user_answer, correct_answer):
    return user_answer == correct_answer

def give_property(animal):
    response = openai.chat.completions.create(
        model='gpt-4o',
        messages=[
            {'role': 'system', 'content': f'Give me a characteristic of the animal {animal}, but never say the name of the animal.'},
        ],
        max_tokens=100
    )
    return response.choices[0].message.content

def play_game():
    prompt, answer = get_clue()
    print(prompt)
    while True:
        user_input = input("Your guess: ")
        if check_answer(user_input, answer):
            print("Correct! You guessed the animal.")
            break
        else:
            print("Incorrect. Here's a hint:")
            hint = give_property(answer)
            print(hint)

play_game()