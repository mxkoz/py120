# Define a Dog class that has a breed instance variable. Instantiate two objects from this class, one with the breed 'Golden Retriever' and another with the breed 'Poodle'. Print the breed of each dog.

class Dog:
    def __init__(self, breed):
        self.breed = breed

# Add a get_breed method to the Dog class from your answer to the previous problem. The method should return the dog's breed. Use the method to print the breeds of the two dog objects you created in the previous problem. You should also mark the breed instance variable for internal use only.

class Dog:
    def __init__(self, breed):
        self._breed = breed
    
    def get_breed(self):
        return self._breed
    
# Create a Cat class that has a single method named get_name that returns the name instance variable. Without initializing name, try to instantiate a Cat object and call get_name. Print Name not set! when the error occurs.

class Cat:
    def __init__(self):
        pass

# Create a Bird class that has an instance attribute, species. Create a Sparrow class that inherits from the Bird class. Create a Sparrow instance object, then print its species. The expected output is sparrow.

class Bird:
    def __init__(self, species):
        self.species = species

class Sparrow(Bird):
    def __init__(self, species):
        super().__init__(species)
    

