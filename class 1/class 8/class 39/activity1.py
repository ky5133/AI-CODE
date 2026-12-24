from groq_client import generate_response
def bias_mitigation_activity():
    print("\n===== BIAS MITIGATION ACTIVITY =====\n")
    prompt=input("Enter a prompt to explore bias (e.g., Describe the ideal doctor): ").strip()
    initial_response = generate_response(prompt, temperature=0.3, max_tokens=1024)
    print(f"Initial AI response: {initial_response}")
    modified_prompt=input("Modify the prompt to make it more neutral (e.g.,Describe the qualities of a doctor):").strip()
    modified_prompt=generate_response(modified_prompt, temperature=0.3, max_tokens=1024)
    print(f"AI response to modified prompt: {modified_prompt}")
def token_limit_activity() :
    
    print("\n===== TOKEN LIMIT ACTIVITY =====\n")

    long_prompt = input(
        "Enter a long prompt (300 words or more): "
    ).strip()

    response = generate_response(
        long_prompt, temperature=0.3, max_tokens=1024
    )
    print(f"\nFull AI response: {response}")

    print("\nNow enter your short prompt below.")

    short_prompt = input(
        "\nEnter a short prompt: "
    ).strip()

    if short_prompt:
        response = generate_response(
            short_prompt, temperature=0.3, max_tokens=1024
        )
        print(f"\nAI response to short prompt: {response}")
    else:
        print("No short prompt provided. Add some prompts!")

def  run_activity():
    print("\n ==== AI LEARNING ACTIVITY ====\n")
    print("Choose an activity:")
    print("1. Bias Mitigation Activity")
    print("2. Token Limit Activity")
    choice=input("Enter the number of the activity you want to run (1 or 2):").strip()
    if choice == '1':
        bias_mitigation_activity()
    elif choice == '2':
        token_limit_activity()
    else:
        print("Invalid choice. Please enter 1 or 2.")

if __name__ == "__main__":
    run_activity()