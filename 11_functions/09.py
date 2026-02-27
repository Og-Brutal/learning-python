                    # GENRATOR FUNCTIONS 
                            # Code          
# ------------------------------------------------------------

# def even_genrator(limit):
#     li=[]
#     for i in range(2,limit+1,2):
#         li.append(i)
#     return li

# for i in even_genrator(10):
#     print(i)

# ------------------------------------------------------------

def even_generator(limit):
    for i in range(2,limit+1,2):
        yield i

r=even_generator(10)
print(r.__next__())
print(r.__next__())
print(r.__next__())
print(r.__next__())
print(r.__next__())

for i in even_generator(10):
    print(i)




# 1. What happens when you call a generator function?

# When you call something like:

# r = even_generator(10)


# Python does not run the function body immediately.

# Instead, it creates a generator object.

# That object contains:

# A pointer to the function’s code.

# An execution frame with local variables (i, limit, etc.).

# An instruction pointer (like a bookmark of "where to resume").

# An internal flag that marks whether it is finished or still active.

# 🔹 2. What happens when you call r.__next__() (or next(r))?

# Python looks at the generator’s current instruction pointer.

# If it’s the first time, the function starts execution from the top.

# It runs code until it hits a yield statement.

# At yield, three things happen:

# The value is returned to the caller.

# The current execution state (local variables, the position in the bytecode) is frozen.

# The function is suspended, not terminated.

# 🔹 3. Where is the state saved?

# Python stores this in the generator object’s frame (gi_frame).

# It keeps:

# Local variable values (i, limit).

# The current line of code (program counter).

# The function’s internal stack (expressions being evaluated).

# This way, when you call __next__() again:

# Python resumes execution exactly after the last yield.

# Local variables still have the same values they had when paused.