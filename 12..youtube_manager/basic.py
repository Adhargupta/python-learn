file = open("new.py","w")                   # Creates a new file

#           We use error handling while dealing with file
try:        
    file.write("Hello Adhar")
finally:
    file.close()

#           Using with
with open("youtube.py","w") as file:
    file.write("Hellow Adhar")