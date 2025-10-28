# Create s script that prints out the user's name

# name = str(input("What is your name? "))

# print(f'Welcome {name}, to python for bioinformatics!')

def greet_user():
    """Function to take the name of the user and print a greeting message.
    Args:
        username (str): The name of the user.
    Returns:
        None
    """
    username = input("What is your name? ")
    if username.isdigit():
        raise TypeError("The username must be a string.")
    print(f'Welcome {username}, to python for bioinformatics!')

if __name__ == "__main__":
    try:
        greet_user()
    except Exception as e:
        print(f'Error: {e}')
