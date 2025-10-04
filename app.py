import random
from flask import Flask, render_template, request

# Initialize the Flask application
app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def play_game():
    """
    Handles the main game logic for Rock, Paper, Scissors.
    - GET: Renders the initial game page.
    - POST: Processes the user's choice, determines the winner, and shows the result.
    """
    # Initialize variables to be sent to the template
    user_choice = None
    computer_choice = None
    result = None

    if request.method == 'POST':
        # Get the user's choice from the form submission
        user_choice = request.form.get('choice')

        # Define the possible choices for the computer
        choices = ['rock', 'paper', 'scissors']
        computer_choice = random.choice(choices)

        # Determine the winner
        if user_choice == computer_choice:
            result = "It's a tie!"
        elif (user_choice == 'rock' and computer_choice == 'scissors') or \
             (user_choice == 'scissors' and computer_choice == 'paper') or \
             (user_choice == 'paper' and computer_choice == 'rock'):
            result = 'You win!'
        else:
            result = 'Computer wins!'

    # Render the HTML template, passing in the game state
    return render_template(
        'index.html',
        user_choice=user_choice,
        computer_choice=computer_choice,
        result=result
    )

if __name__ == '__main__':
    # This allows the app to be run directly with 'python app.py'
    # The 'debug=True' option provides helpful error messages and reloads the server on code changes.
    app.run(debug=True)
