# Create three modules:
#Module A: class Animal
#Module B: class Walkable
#Module C: class Dog that inherits from both Animal and Walkable
#Demonstrate method resolution order (MRO) by calling overridden methods and
#printing the MRO.


class Animal:
    def m1(self):
        print("it is a animal")
class Walkable:
    def m1(self):
        print("Animal can wlak")
from modules import *
from modules.A import Animal
from modules.B import Walkable


class dog(Animal,Walkable):
    def m1(self):
        pass
d=dog()
print(d.m1())
print(dog.mro())

#1. Write a Python program that attempts to dynamically import a module at
#runtime. The program should only import the module if it actually exists;
#otherwise, it should print "Module does not exist".

a=10
b=20


import importlib
a=input()
try:
    x=importlib.import_module(a)
    print("a modele exist")
except Exception as e:
    print("module not exist",e)

