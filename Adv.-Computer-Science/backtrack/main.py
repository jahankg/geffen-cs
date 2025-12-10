CLASSES = [
    "Calculus",
    "Physics",
    "Rhetoric",
    "French",
    "Computer Science",
    "Chemistry",
    "Biology"
]

DAYS = ["Tuesday", "Wednesday", "Thursday"]

CONSTRAINTS = [
    ("Calculus", "Physics"),
    ("Calculus", "Rhetoric"),
    ("Physics", "Computer Science"),
    ("Physics", "Rhetoric"),
    ("Physics", "French"),
    ("Computer Science", "Biology"),
    ("Computer Science", "Rhetoric"),
    ("Computer Science", "Chemistry"),
    ("Computer Science", "French"),
    ("Rhetoric", "Chemistry"),
    ("Chemistry", "Biology")
]

def select_unassigned_variable(assignment):
    for var in CLASSES:
        if var not in assignment:
            return var
    return None

def consistent(assignment):
    for (class1, class2) in CONSTRAINTS:
        if class1 in assignment and class2 in assignment:
            if assignment[class1] == assignment[class2]:
                return False
    return True

def backtrack(assignment):
    if len(assignment) == len(CLASSES):
        return assignment

    var = select_unassigned_variable(assignment)

    for value in DAYS:
        new_assignment = assignment.copy()
        new_assignment[var] = value
        if consistent(new_assignment):
            result = backtrack(new_assignment)
            if result is not None:
                return result
    return None

def print_schedule():
    for day in DAYS:
        print(day+":")
        for cls, assigned_day in backtrack({}).items():
            if assigned_day == day:
                print(" - "+cls)

print_schedule()
