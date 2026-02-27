tup1=(1,2,3,4)
# tuples are immutable
print(tup1)



dict={"a":1,"b":2}
list=[1,2,3,4,5]
tup2=tuple(dict.values());
print(tup2)


tup3=(4,)
print(type(tup3))

tup4=tuple(x**2 for x in range(5))
print(tup4)




# Feature	tuple() Constructor	Literal ( … ) Tuple
# Can take iterable	✅ Yes (list, string, set, dict, generator)	❌ No, only explicit elements
# Empty tuple	✅ tuple() → ()	✅ ()
# Single element	✅ tuple([5]) → (5,)	✅ (5,)
# Performance	Slightly slower (function call)	Faster, direct object creation
# Readability	Converts any iterable	Explicitly shows elements