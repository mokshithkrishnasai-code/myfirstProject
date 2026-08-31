# Welcome Message Program
# This program takes name and age as input and displays a personalized welcome message

def get_welcome_message(name, age):
    """
    Generate a personalized welcome message based on name and age
    
    Args:
        name (str): The person's name
        age (int): The person's age
    
    Returns:
        str: A personalized welcome message
    """
    if age < 13:
        return f"Welcome, young {name}! 🎉 You are {age} years old. Have fun and keep learning!"
    elif age < 18:
        return f"Welcome, {name}! 👋 Great to see you here at {age} years old. Let's make it awesome!"
    elif age < 65:
        return f"Welcome, {name}! 🌟 At {age} years old, you're in a great phase of life. Excited to have you here!"
    else:
        return f"Welcome, {name}! 👴 You bring wisdom at {age} years old. Great to have you with us!"


def main():
    """Main function to run the welcome program"""
    print("=" * 50)
    print("       WELCOME MESSAGE PROGRAM")
    print("=" * 50)
    print()
    
    # Get user input
    name = input("Please enter your name: ").strip()
    
    try:
        age = int(input("Please enter your age: "))
        
        # Validate age
        if age < 0:
            print("❌ Please enter a valid age (0 or above).")
            return
        
        # Display welcome message
        print()
        print("-" * 50)
        welcome_msg = get_welcome_message(name, age)
        print(welcome_msg)
        print("-" * 50)
        
    except ValueError:
        print("❌ Error: Please enter a valid number for age.")


if __name__ == "__main__":
    main()
