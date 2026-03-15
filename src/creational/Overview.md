### When to use

## 1. When at the beginning types and dependencies of objects with wich code should work are unknown
# Note: It allows to separate business logic with concrete objects, so when time comes to extend transport in logistic app for example we had CarTransport and need to create ShipTransport the main logic will be the same, details will be on concrete class to easily extend 

## 2. When you want to allow users to extend parts of framework or library
# Note: For example we have UI framework, all buttons are rectangles, and we want to add round, we are createing class RoundButton, how to make our framework create round ones instead of rectangle? You are creating UIWithRoundButtons form framework's base class UIFramework, and we should override something like "create_button" method to wire RoundButton, then we should use UIWithRoundButtons, instead of standard UIFramework

## 3. To save system's resources, reusing already created objects, instead of creation new ones
# Note: Working with heavy or resources demanding objects like DB connection, file system and so on, factory method can be a place to put the code once and reuse without creating storage and keeping track of all created objects, check if it is created and return or create, probably constructor can be the place, however constructor is must return new object usually, so factory method can be a solution and sometimes can be more convinient to extend and override.