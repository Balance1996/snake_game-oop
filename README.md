Snake_game readme
OOP Snake Game
A classic Snake game refactored from procedural Python into an object-oriented structure.
This project was completed through guided implementation and debugging, with a focus on understanding class responsibilities, object interaction and game-loop management.
Features
•	Snake movement using WASD.
•	Food collection and snake growth.
•	Wall and self-collision detection.
•	Score tracking.
•	Persistent high-score storage using file handling.
•	Game Over screen.
•	Restart functionality using R.
Project Structure
File	Responsibility
snakemaingame.py	Initializes objects, registers keyboard controls and manages restart.
snakeclass.py	Manages snake creation, movement, growth and resetting.
snakefood.py	Handles food creation and random positioning.
snakescoreboard.py	Manages current score, high score and file persistence.
gameclass.py	Coordinates collisions, scoring, game state and the game loop.
Python Concepts Practised
•	Object-oriented programming (OOP)
•	Classes, objects and inheritance
•	Constructors and instance attributes
•	Instance methods
•	Separation of responsibilities
•	Lists and object references
•	File handling (open, read, write)
•	Exception handling
•	Event-driven programming
•	Turtle graphics and timer-based game loops
•	Debugging and integration
Controls
Key	Action
W	Move up
S	Move down
A	Move left
D	Move right
R	Restart after Game Over
Running the Project
1.	Ensure Python is installed.
2.	Download or clone this repository.
3.	Run snakemaingame.py.
The project uses Python's built-in turtle module.
Learning Reflection
This was a guided refactoring project. The original procedural implementation was developed into a multi-class structure with assistance during implementation and debugging.
The main learning challenge was coordinating multiple objects and understanding how their responsibilities interact, particularly during game-loop execution, collision handling and restarting.
The next objective is to independently reproduce and extend these OOP concepts in future projects.
________________________________________
Educational project. Built as part of my Python programming journey.
