import numpy as np


def print_basic_info(scores, students, subjects):
    print(f"Shape: ",scores.shape)
    print(f"dtype: ",scores.dtype)
    print(f"Number of students: ",len(students))
    print(f"Number of subjects: ",len(subjects))


def print_student_averages(scores, students):
    student_averages = scores.mean(axis=1)

    for student, average in zip(students, student_averages):
        print(f"{student} average: {average:.2f}")
        


def print_subject_averages(scores, subjects):
    
    subject_averages = np.mean(scores, axis=0)

    for subject, average in zip(subjects, subject_averages):
        print(f"{subject} average: {average:.2f}")


def print_highest_and_lowest(scores):
    highest = np.max(scores)
    lowest = np.min(scores)
    print("Highest score: ", highest)
    print("Lowest score: ", lowest)


def print_best_and_weakest_student(scores, students):
     student_averages = scores.mean(axis=1)
     weakest_student = np.argmin(student_averages)
     storgest_student = np.argmax(student_averages)
     print(f"Best students: {students[storgest_student]} with average {student_averages[storgest_student]}")
     print(f"Weakest students: {students[weakest_student]} with average {student_averages[weakest_student]}")


def print_best_and_weakest_subject(scores, subjects):
    average_subject_scores = np.mean(scores, axis=0)
    weakest_subject = np.argmin(average_subject_scores)
    strogest_subject = np.argmax(average_subject_scores)

    print(f"Best subject: {subjects[strogest_subject]} with average {average_subject_scores[strogest_subject]}")
    print(f"Weakest subject: {subjects[weakest_subject]} with average {average_subject_scores[weakest_subject]}")


def print_passing_and_failing(scores, passing_score=70):
    passing_scores = scores[scores >= passing_score]
    failing_scores = scores[scores < passing_score]
    print(f"Passing scores count: {len(passing_scores)}")
    print(f"Failing scores count: {len(failing_scores)}")
    print(f"Failing scores: {failing_scores}")


def print_scores_above_threshold(scores, threshold=90):
    above_scores = scores[scores > threshold]
    print(f"Above threshold: {above_scores}")

def print_curved_scores(scores, curve_amount=5):
    curved_scored = np.minimum(scores+curve_amount, 100)
    print(f"Curved scores:\n{curved_scored}")

def print_subject_standard_deviation(scores, subjects):
    subject_std = np.std(scores, axis=0)

    for subject, std in zip(subjects, subject_std):
        print(f"{subject} standard deviation: {std:.2f}")


def main():
    scores = np.array([
        [80, 90, 85],
        [70, 75, 78],
        [95, 88, 92],
        [60, 65, 70],
        [88, 76, 91]
    ])

    students = np.array(["Ali", "Sara", "John", "Mina", "Omar"])
    subjects = np.array(["Math", "English", "Science"])

    print_basic_info(scores, students, subjects)
    print_student_averages(scores, students)
    print_subject_averages(scores, subjects)
    print_highest_and_lowest(scores)
    print_best_and_weakest_student(scores, students)
    print_best_and_weakest_subject(scores, subjects)
    print_passing_and_failing(scores)
    print_scores_above_threshold(scores)
    print_curved_scores(scores)
    print_subject_standard_deviation(scores, subjects)


if __name__ == "__main__":
    main()



