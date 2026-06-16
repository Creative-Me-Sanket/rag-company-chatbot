from agent import decide_tool

question = input("Question: ")

tool = decide_tool(question)

print(tool)