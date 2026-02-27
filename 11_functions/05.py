# Default Paramters

def greet(name="User"):
    return 'hello '+name+' !' # now name is rquired positional argument means it should be exist not allowed none because its value must given


print(greet())
print(greet("Wahab"))


# Because Python cannot assign None or any placeholder automatically unless you explicitly provide a default.
# So when you ask “what is assigned to name?” → the answer is:nothing  and give error without default parameter