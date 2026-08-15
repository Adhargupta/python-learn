list = [{"name":"Adhar","time":"20 min"},{"name":"Gupta","time":"40 min"}]
# print(list)

# ********************************************************************************************************************* #

# # Enumerate means to get the index of the list along with the value of the list 
# print(enumerate(list))                      # this returns object hich can be accessed by for loop

# ********************************************************************************************************************* #

# for i in enumerate(list):
#     print(i)                                # This returns the index and value of the list in tuple () form

# ********************************************************************************************************************* #

# for index,value in enumerate(list):
#     print(f"{index} : {value}")             # This returns the index and value of the list in tuple () form

# ********************************************************************************************************************* #

for index,value in enumerate(list,start=1):                      # This starts the index from 1 instead of 0
    print(f"{index} : {value['name']} and {value['time']}")             # This returns the index and value of the list in tuple () form