from abc import ABC, abstractmethod
'''
Abstract Method: In Python, abstract method feature is not a default feature. 
To create abstract method and abstract classes we have to import the "ABC" and "abstractmethod" classes from abc (Abstract Base Class) library. 
Abstract method of base class force its child class to write the implementation of the all abstract methods defined in base class. 
If we do not implement the abstract methods of base class in the child class then our code will give error. In the below code method_1 is a abstract method created using @abstractmethod decorator.
'''

class BaseClass(ABC):
    @abstractmethod
    def method(self):
        pass  
    
    
    
# remove nestead records from tuple

    
    
