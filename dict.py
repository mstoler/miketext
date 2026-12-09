dict = {}
# Mike Test
# Really made in the branch
dict['town']='chatham'
dict['street'] = 'Riveredge Drive'

print(dict)

dict['town']='summit'
print(dict)


# update to merge in values
user = {"name": "Alice", "age": 25}
# Update existing key 'age' and add a new key 'city'
user.update({"age": 26, "city": "New York"})

print(user)

print(f"user keys: {user.keys()}")

galleries_1234 = [
('A','B'),
('C','D')
]

print(f"Type of Gallery {type(galleries_1234)}")

art_galleris = {}
art_galleris.update(galleries_1234)

print(art_galleris)


for key, value in art_galleris.items():
  print(key, value)

