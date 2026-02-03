#Topshiriq_1
# from collections import namedtuple
# talaba=namedtuple("u",["name","age","score"])

# u=[
#     ("ali",20,78),
#     ("eshmat",12,90),
#     ("sobir",15,89),
#     ("toxir",80,100),
#     ("qobil",35,98)
# ]
# print("ballar 80 dan yuqori talabalar")
# for i in u:
#     if i.score > 80:
#         print(f"ism: {i.name},Yosh: {i.age}, ball: {i.score}")

#Topshiriq_2

# from collections import namedtuple

# Product = namedtuple("Product", ["name", "price", "quantity"])

# products = [
#     Product("Telefon", 25000, 3),
#     Product("Noutbuk", 80000, 2),
#     Product("Televizor", 120000, 1),
#     Product("Sovutkich", 50000, 5),
#     Product("Konditsioner", 70000, 2)
# ]

# for i in products:
#     yangi = i.price * i.quantity
#     if yangi > 100000:
#         print(f"{i.name} - Umumiy narx: {yangi}")


#Topshiriq_3
# def pair_num():
#     for i in range(1,21):
#         if i %2==0:
#             yield i
# for i in pair_num():
#     print(i) 

#Topshiriq_4

# class Teskari:
#     def __init__(self, data):
#         self.data = data
#         self.index = len(data)  

#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.index == 0:
#             raise StopIteration
#         self.index -= 1
#         return self.data[self.index]

# numbers = [10, 20, 30]
# for i in Teskari(numbers):
#     print(i)

#Topshiriq_5

# class Element:
#     def __init__(self, data):
#         self.data = data
#         self.index = 0

#     def __iter__(self):
#         return self

#     def __next__(self):
#         while self.index < len(self.data):
#             value = self.data[self.index]
#             self.index += 1
#             if value > 5:
#                 return value
#         raise StopIteration
# numbers = [2, 4, 6, 8, 10]
# for n in Element(numbers):
#     print(n)

#Topshiriq_6

# class Element:
#     def __init__(self, data):
#         self.data = data
#         self.index = 1  

#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.index >= len(self.data):
#             raise StopIteration
#         value = self.data[self.index]
#         self.index += 2   
#         return value
    
# numbers = [10, 20, 30, 40, 50]
# for n in Element(numbers):
#     print(n)

#Topshiriq_7

# class MUsbat_son:
#     def __init__(self, data):
#         self.data = data
#         self.index = 0

#     def __iter__(self):
#         return self

#     def __next__(self):
#         while self.index < len(self.data):
#             value = self.data[self.index]
#             self.index += 1
#             if value > 0:  
#                 return value
#         raise StopIteration

# son = [-5, 0, 3, -2, 7, 10, -1]
# for i in MUsbat_son(son):
#     print(i)


#Topshiriq_8
# def numbers():
#     for i in range(1, 11):
#         yield i

# for i in numbers():
#     print(i)

#Topshiriq_9

# def numbers():
#     for i in range(2, 51, 2):  
#         yield i

# for i in numbers():
#     print(i)

#Topshiriq_10

# def my_range(start, end):
#     current = start
#     while current < end:   
#         yield current
#         current += 1
# for i in my_range(1, 10):
#     print(i)

#Topshiriq_11

# def Kvadrat(N):
#     for i in range(1,N+1):
#         yield i*i

# for i in Kvadrat(20):
#     print(i)

#Topshiriq_12
# def Sonlar():
#     for i in range(1,101):
#         if i%3==0 and i%5==0:
#          yield i

# for i in Sonlar():
#    print(i)

#Topshiriq_13

# def unli(matn):
#     for i in matn:
#         if i.lower() in "aeiou":
#             yield i
# soz="salom aalijon qaleysan"
# for i in unli(soz):
#     print(i)

#Topshiriq_14
# def musbat(range):
#     for i in range:
#         if i>0:
#             yield i
# son=[2,4,23,45,70,12]
# for i in musbat(son):
#     print(i)

#Topshiriq_15

# def toqlar():
#     for i in range(1,16):
#         if i%2==1:
#             yield {i: i}
# for i in toqlar():
#     print(i)

#Topshiriq_16
# def number():
#     for i in range(1,51):
#         if i%3==0:
#             yield {i: i*2}
# for i in number():
#     print(i)