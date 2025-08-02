d ={1:"hello",2:"helloworld",3:"hello"}

print(d.get(1))  # Get the value for key 1 from dictionary d
print(d.items())  # Get all key-value pairs from dictionary d
print(d.keys())  # Get all keys from dictionary d
print(d.values())  # Get all values from dictionary d
d.update({4:"why",5:"this"})  # Add/update multiple key-value pairs in dictionary d

print(d)  # Print the updated dictionary d

d.pop(1)  # Remove the item with key 1 from dictionary d
print(d)  # Print dictionary d after removing key 1

d.popitem()  # Remove and return the last inserted key-value pair from dictionary d
print(d)  # Print dictionary d after popitem()

t=(1,2,3,4)
d1={}
print(d.fromkeys(t,20))  # Create a new dictionary with keys from tuple t and value 20

