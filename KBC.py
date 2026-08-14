questions = [
    {
        "question": "Who is the GOAT?",
        "Options": ["A.Ronaldo", "B.Messi", "C.Neymar"],
        "Answer": "A",
        "prize": 1000
    },
    {
        "question": "Who is Max Verstappen?",
        "Options": ["A.Chief", "B.F1 Driver", "C.Footballer"],
        "Answer": "B",
        "prize": 2000
    },
    {
        "question": "What is 9 x 9?",
        "Options": ["A.2", "B.13", "C.81"],
        "Answer": "C",
        "prize": 3000
    }
]

Prize_Money = 0

print("Welcome to KBC!\n")

for q in questions:
    print(q["question"])
    for option in q["Options"]:
        print(option)

    answer = input("Enter your Answer (A/B/C): ")

    if answer.upper() == q["Answer"]:
        Prize_Money = Prize_Money + q["prize"]
        print(f"Correct! You won Rs{q['prize']}. Total so far: Rs{Prize_Money}\n")
    else:
        print("Wrong Answer. Game Over.\n")
        break

print("Final Winning is:", Prize_Money)