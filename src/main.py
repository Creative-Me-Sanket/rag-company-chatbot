from agent import decide_tool
from tools import(
    search_policy,
    calculator,
    current_time
)

print("=" * 50)
print("Company Policy Agent")
print("=" * 50)


while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        break

    # -----------------------------
    # STEP 1
    # Tool Selection
    # -----------------------------

    tool = decide_tool(question)

    print(f"\n[Agent Selected Tool]")
    print(tool)

    # -----------------------------
    # STEP 2
    # Execute Tool
    # -----------------------------

    if tool == "search_policy":

        result = search_policy(question)

    elif tool == "calculator":

        result = calculator(question)

    elif tool == "current_time":

        result = current_time()

    else:

        result = "No matching tool found."

    # -----------------------------
    # STEP 3
    # Show Result
    # -----------------------------

    print("\n[Tool Result]")
    print(result)

#What is the leave policy?