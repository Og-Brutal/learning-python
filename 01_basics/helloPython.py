print('hello python')

def kese(n):
    print(n)
    print('i am here')
    print('i am here')

kese([1,2,3,4])

chai_one='lemon'
chai_two='adrak'
chai_three='masala'


# python converts this file in bytecode so bytecode is different from machine code it runs on VM(virual machine) 
# python has its own PVM so byte code runs on it . bytecode means you can run it on any device if you have.pyc file of original because it firstly
# given to PVM then pvm convert it to appropriate machine code.


# 1. Compiled Language

# Definition: Code is translated into machine code (binary) by a compiler before execution.

# Execution Process:

# Source Code (.c, .cpp, .java) → Compiler → Machine Code (.exe) → Run


# Speed: Runs faster because it's already translated to machine code.

# Errors: Found at compile time (before running the program).

# Examples: C, C++, Rust, Go, Swift.

# 2. Interpreted Language

# Definition: Code is translated line-by-line into machine code during execution by an interpreter(PVM).

# Execution Process:

# Source Code (.py, .js, .php) → Interpreter → Run


# Speed: Slower because translation happens while running.

# Errors: Found at runtime (when the interpreter reaches that line).

# Examples: Python, JavaScript, Ruby, PHP.


# the whole file compiled into bytecode this pyc file given to interpreter(PVM) that one by  one iterpret it and make its machine code



# you can import whole file of same directorty
# using import filename
# if you want some function from this file then
# from filename import modulename
# python also has some files like os you can use theri functions
# when you import some file or some module thena pyc folder makes on every run it created but hidden
# but on import it is visible


# you can use shell of python by writing this in terminal
# python
# now you can run python code in this for checking some portion of code

# some more things that 'mutable and immutable'

# immutable that means these things cannot be changed internally like
# string name='wahab' so now i can not capital or replace a in this string
# but you can change its reference like name=''abdul
# mutable is opposite to it
