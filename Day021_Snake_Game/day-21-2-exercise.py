piano_keys = ['a', 'b', 'c', 'd', 'e', 'f', 'g']

# only include position 2 to before 5 (c,d,e)
print(piano_keys[2:5])

# include only from position 2 to the end (c,d,e,f,g)
print(piano_keys[2:])

# include everything prior to position 5 (a,b,c,d,e)
print(piano_keys[:5])

# start from position 2 to end at position 5 and skip every 2nd item
print(piano_keys[2:5:2])

# go from beginning to end and skip every 2nd
print(piano_keys[::2])

# starts from the end of list and work in negative direction
# e.g., work backwards
print(piano_keys[::-1])

print(piano_keys[2::])

print(piano_keys[2::5])
