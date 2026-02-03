# from collections import namedtuple
# User=namedtuple("user",["id","name","lastname","birth_year"])
# users=[
#     (1,"toxir","toxirov",1990)
#     (1,"eshmat","toxirov",1990)
#     (1,"toshmat","toxirov",1990)
#     (1,"alijon","toxirov",1990)
# ]
# for user in users:
#     u=User(*user)
#     print(u.name,u.lastname,u.birth_year)


# Sequence types,itearbles

# str
# list
# range
# tuple
# bytes
# bytearray
#dict
#set


#---------------------------

# users=["toxir","sobir","eshmat","toshmat"]

# user_iterator=iter(users)

# print(next(user_iterator))
# print(next(user_iterator))
# print(next(user_iterator))
# print(next(user_iterator))
# print(next(user_iterator))

#-----------------------------
# users=["toxir","sobir","eshmat","toshmat"]
# user_iterator=users.__iter__()
# print((user_iterator.__next__()))
# print((user_iterator.__next__()))
# print((user_iterator.__next__()))

#------------------------------------

# class MyRange:
#     def __init__(self,start,stop,step=1):
#         self.start=start
#         self.stop=stop
#         self.step=step

#     def __iter__(self):
#         return self
    
#     def __next__(self):
#         self.start+=self.step
#         if self.start>self.stop:
#             raise StopIteration
#         return self.start-self.step
    
# for i in MyRange(start=0,stop=11,step=2):
#     print(i)

        
#-------------------------------------------


# def pair_number():
#     for i in range(1,11):
#         if i%2==0:
#             yield i

# for i in pair_number():
#     print(i)

#-------------------------------------------





