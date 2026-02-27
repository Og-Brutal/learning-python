name="wahab"
reversed_name="";
for i in range(len(name)-1,-1,-1):
    reversed_name=reversed_name+name[i]
print(reversed_name);


reversed_name="";
for char in name:
    reversed_name=char+reversed_name

print(reversed_name)

# so the char is string so char+reverserd string means sipmple 'a' +''
# next iteration 'b'+'a'='ba' assigned to reverversedname

# string + char works because both are strings.

# Concatenation doesn’t modify the old string — it creates a brand new string.

# Immutability is preserved: "wahab" never changes; instead, "bahaw" (a new string) is created when reversing.