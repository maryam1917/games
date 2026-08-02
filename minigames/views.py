import random
from django.shortcuts import render


# ---------------------------------------------------------
# HOME PAGE — links to all 3 games
# ---------------------------------------------------------
def home(request):
    return render(request, 'games/home.html')


# ---------------------------------------------------------
# GAME 1: NUMBER GUESSING GAME
# ---------------------------------------------------------
# How it works without sessions/forms.py:
# - The secret number and the attempt count are stored in
#   HIDDEN input fields inside the HTML form.
# - Every time the form is submitted (GET), those hidden
#   values come back to us in request.GET, so the game
#   "remembers" its state between requests.
def number_guess(request):
    secret = request.GET.get('secret')
    attempts = request.GET.get('attempts')
    guess = request.GET.get('guess')

    message = None
    game_over = False

    if secret is None:
        # First time loading the page -> start a new game
        secret = random.randint(1, 50)
        attempts = 0
        message = "I'm thinking of a number between 1 and 50. Can you guess it?"
    else:
        secret = int(secret)
        attempts = int(attempts)

        if guess is not None and guess != '':
            guess = int(guess)
            attempts += 1

            if guess < secret:
                message = f"{guess} is too LOW. Try again!"
            elif guess > secret:
                message = f"{guess} is too HIGH. Try again!"
            else:
                message = f"Correct! The number was {secret}. You got it in {attempts} attempts."
                game_over = True

    context = {
        'secret': secret,
        'attempts': attempts,
        'message': message,
        'game_over': game_over,
    }
    return render(request, 'games/number_guess.html', context)


# ---------------------------------------------------------
# GAME 2: TRIVIA QUIZ
# ---------------------------------------------------------
# How it works without sessions/forms.py:
# - The current question number (q) and running score are
#   passed back and forth through the URL's query string
#   (?q=1&score=2), the same way "secret" and "attempts"
#   are passed as hidden fields in the number guess game.
# - Clicking an answer link submits a GET request with the
#   chosen answer's index, so we can check it and show
#   feedback before moving to the next question.
QUESTIONS = [
    {
        'question': "What does HTML stand for?",
        'options': [
            "Hyper Trainer Marking Language",
            "Hyper Text Markup Language",
            "Hyper Text Marketing Language",
            "Hyper Text Making Language",
        ],
        'answer': 1,
    },
    {
        'question': "Which programming language is Django written in?",
        'options': ["Ruby", "Java", "Python", "PHP"],
        'answer': 2,
    },
    {
        'question': "What symbol starts a Django template tag?",
        'options': ["<%", "{%", "[%", "(%"],
        'answer': 1,
    },
    {
        'question': "Which HTTP method is used just to retrieve data?",
        'options': ["POST", "GET", "PUT", "DELETE"],
        'answer': 1,
    },
    {
        'question': "In Django, what does 'ORM' stand for?",
        'options': [
            "Object Relational Mapping",
            "Online Resource Manager",
            "Object Resource Model",
            "Operational Range Mapping",
        ],
        'answer': 0,
    },
]


def trivia_quiz(request):
    q_index = int(request.GET.get('q', 0))
    score = int(request.GET.get('score', 0))
    answer = request.GET.get('answer')

    finished = q_index >= len(QUESTIONS)
    question = None
    feedback = None
    next_q = q_index

    if not finished:
        question = QUESTIONS[q_index]

        if answer is not None:
            answer = int(answer)
            correct = (answer == question['answer'])

            if correct:
                score += 1
                feedback = f"Correct! ✅ \"{question['options'][question['answer']]}\" is right."
            else:
                feedback = f"Not quite. ❌ Correct answer: \"{question['options'][question['answer']]}\""

            next_q = q_index + 1

    context = {
        'finished': finished,
        'question': question,
        'q_index': q_index,
        'score': score,
        'total': len(QUESTIONS),
        'feedback': feedback,
        'next_q': next_q,
    }
    return render(request, 'games/trivia.html', context)


# ---------------------------------------------------------
# GAME 3: DICE ROLL GUESS
# ---------------------------------------------------------
def dice_game(request):
    guess = request.GET.get('guess')

    dice_result = None
    message = None

    if guess is not None and guess != '':
        guess = int(guess)
        dice_result = random.randint(1, 6)

        if guess == dice_result:
            message = f"You guessed {guess} and the dice landed on {dice_result}. YOU WIN! 🎲"
        else:
            message = f"You guessed {guess} but the dice landed on {dice_result}. Try again!"

    context = {
        'options': range(1, 7),
        'guess': guess,
        'dice_result': dice_result,
        'message': message,
    }
    return render(request, 'games/dice.html', context)
