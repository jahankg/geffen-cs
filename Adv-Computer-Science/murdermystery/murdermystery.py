from logic import *   
        
Derek = Symbol("Derek")
Celine = Symbol("Celine")
Jahan = Symbol("Jahan")

Laptop = Symbol("Laptop")
Cable = Symbol("Cable")
Book = Symbol("Book")

Rm235 = Symbol("Rm235")
Makerspace = Symbol("Makerspace")
Dining = Symbol("Dining")

Knowledge = And(
    # One of the three weapons
    Or(Laptop, Cable, Book),
    Not(And(Laptop, Cable)),
    Not(And(Laptop, Book)),
    Not(And(Cable, Book)),

    # One of the three people
    Or(Derek, Celine, Jahan),
    Not(And(Derek, Celine)),
    Not(And(Derek, Jahan)),
    Not(And(Celine, Jahan)),

    # One of the three locations
    Or(Rm235, Makerspace, Dining),
    Not(And(Rm235, Makerspace)),
    Not(And(Rm235, Dining)),
    Not(And(Makerspace, Dining)),

    # Derek was never in Room 235, but one of those things has to do with the murder.
    Not(And(Derek, Rm235)),
    Or(Derek, Rm235),
    
    # Celine's fingerprints were only on the calculus book
    Or(Not(Celine), Book),
    
    #Jahan's fingerprints were not on the laptop
    Or(Not(Jahan), Not(Laptop)),

    # The Calculus book never left the dining commons and other items were never in the dining commons.
    Or(Not(Book), Dining),
    Or(Not(Dining), Book),

    # I guessed Jahan and the laptop and the makerspace but at least one those three was wrong.
    Or(Not(Jahan), Not(Laptop), Not(Makerspace)),

    # Security camera's show that Celine was never in the makerspace.
    Not(And(Celine, Makerspace)),
    
    # Derek's fingerprints werent on the charging cable
    Not(And(Derek, Cable)),

    # I guessed Jahan in Room 235 and the charging cable and I was wrong.
    Or(Not(Jahan), Not(Rm235), Not(Cable)),
    
    # The murder was not in the dining commons
    Not(Dining)
)
 
Weapon = "laptop" if model_check(Knowledge, Laptop) else "cable" if model_check(Knowledge, Cable) else "book" if model_check(Knowledge, Book) else "Unknown"
Killer = "Derek" if model_check(Knowledge, Derek) else "Celine" if model_check(Knowledge, Celine) else "Jahan" if model_check(Knowledge, Jahan) else "Unknown"
Location = "room 235" if model_check(Knowledge, Rm235) else "the makerspace" if model_check(Knowledge, Makerspace) else "the dining commons" if model_check(Knowledge, Dining) else "Unknown"

print(Killer + " in " + Location + " with the " + Weapon)

# print("Laptop", model_check(Knowledge, Laptop))
# print("Cable", model_check(Knowledge, Cable))
# print("Book", model_check(Knowledge, Book))

# print("Derek", model_check(Knowledge, Derek))
# print("Celine", model_check(Knowledge, Celine))
# print("Jahan", model_check(Knowledge, Jahan))

# print("Rm235", model_check(Knowledge, Rm235))
# print("Makerspace", model_check(Knowledge, Makerspace))
# print("Dining", model_check(Knowledge, Dining))