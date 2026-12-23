from groq_client import generate_response
def reinforcement_learning_activity():
    print("/n===REINFORCEMENT LEARNING ACTIVITY===")
    prompt=input("Enter a prompt for reinforcement learning: ").strip()
    initial_response=generate_response(prompt,temperature=0.3,max_tokens=1024)
    print(f"/n AI Initial Response: {initial_response}")
    try:
        rating=int(input("Rate the response from 1(bad) to 5(good):").strip())
        if rating < 1 or rating > 5:
            print("Invalid rating using 3")
            rating=3
    except ValueError:
        print("Invalid rating using 3")
        rating=3

    feedback = input("Provide feedback for improvement: ").strip()
    improved_response = f"{initial_response} (Improved with your feedback: {feedback})"
    print(f"/n AI Improved Response: {improved_response}")
    print("\n Reflection ")
    print("1.How did the model's response change after the feedback?")
    print("2.How doe reinforcement learning improve the model's perormance over time?")

def role_based_prompt_activity():
    print("\n===ROLE-BASED PROMPT ACTIVITY===")
    category=input("Enter a category (e.g. science,history,math): ").strip()
    item=input("Enter a specific item within that category: ").strip()
    teacher_prompt=f"You are a teacher Explain {item} in the context of {category} in simple terms."
    expert_prompt=f"You are an expert in {category}. Explain {item} in a detailed, technical manner."
    teacher_response=generate_response(teacher_prompt,temperature=0.3,max_tokens=1024)
    expert_response=generate_response(expert_prompt,temperature=0.3,max_tokens=1024)
    print(f"/n----- Teacher's Perspective ------/n{teacher_response}")
    print(f"/n----- Expert's Perspective ------/n{expert_response}")
    print("\n Reflection ")
    print("1.How did the model's response change after the feedback?")
    print("2.How doe reinforcement learning improve the model's perormance over time?")

def run_activity():
    print("\n=== AI Learning Activity ===")
    print("Choose an activity:")
    print("1. Reinforcement Learning Activity")
    print("2. Role-Based Prompt Activity")
    choice=input("Enter 1 or 2: ").strip()
    if choice=="1":
        reinforcement_learning_activity()
    elif choice=="2":
        role_based_prompt_activity()
    else:
        print("Invalid choice. Please enter 1 or 2.")

if __name__=="__main__":
    run_activity()

