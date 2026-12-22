
from src.exam_answer import ExamAnswerGenerator

try:
    generator = ExamAnswerGenerator()

    question = "Explain the concept and applications of Machine Learning."

    answer = generator.generate_answer(question)

    print("EXAM ANSWER GENERATION SUCCESSFUL!")
    print("\nQUESTION:", question)
    print("\nGENERATED 7-8 MARK ANSWER:\n")
    print(answer)

except Exception as e:
    print("EXAM ANSWER TEST FAILED!")
    print(e)
