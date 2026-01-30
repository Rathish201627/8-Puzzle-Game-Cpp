<<<<<<< HEAD
# 8-PUZZLE GAME - MINI PROJECT

## Project Overview

A console-based implementation of the classic 8-Puzzle sliding game in C++. Players arrange numbered tiles (1-8) in order by sliding them into an empty space using keyboard controls.

## 🎮 Game Description

The 8-Puzzle is a sliding puzzle consisting of a 3×3 grid with 8 numbered tiles and one empty space. The objective is to arrange the tiles in numerical order by sliding them into the empty space.

**Goal State:**
```
1 2 3
4 5 6
7 8 0
```
(0 represents the empty space)

## 📁 Project Structure

```
8-Puzzle game/
│
├── src/
│   └── main.cpp              # Main source code file
│
├── docs/
│   ├── ALGORITHM.md          # Algorithm and flowchart documentation
│   ├── EXPLANATION.md        # Step-by-step code explanation
│   ├── VIVA_QUESTIONS.md     # Viva preparation Q&A
│   └── SAMPLE_OUTPUT.txt     # Sample game output
│
├── build/                    # Compiled executable (after compilation)
│   └── 8puzzle.exe
│
└── README.md                 # This file
```

## 🎯 Features

✅ **Console-based Interface** - Clean, text-based UI
✅ **Keyboard Controls** - W/A/S/D for movement
✅ **Move Counter** - Track number of moves
✅ **Win Detection** - Automatic win condition checking
✅ **Input Validation** - Handles invalid moves gracefully
✅ **Clear Instructions** - Built-in game tutorial
✅ **Professional Display** - Formatted grid with borders

## 🕹️ Controls

| Key | Action |
|-----|--------|
| **W** | Move tile DOWN (empty space moves UP) |
| **A** | Move tile RIGHT (empty space moves LEFT) |
| **S** | Move tile UP (empty space moves DOWN) |
| **D** | Move tile LEFT (empty space moves RIGHT) |
| **Q** | Quit game |

## 🛠️ Compilation & Execution

### Windows (MinGW/GCC)
```bash
# Navigate to project directory
cd "8-Puzzle game"

# Compile
g++ src/main.cpp -o build/8puzzle.exe

# Run
build/8puzzle.exe
```

### Windows (Visual Studio)
```bash
# Compile
cl src/main.cpp /Fe:build/8puzzle.exe

# Run
build\8puzzle.exe
```

### Linux/Mac
```bash
# Compile
g++ src/main.cpp -o build/8puzzle

# Run
./build/8puzzle
```

## 📚 Documentation

### For Students & Developers

1. **ALGORITHM.md** - Detailed algorithm explanation with:
   - Step-by-step algorithm
   - Flowcharts
   - Time/space complexity analysis
   - Solvability theory

2. **EXPLANATION.md** - Beginner-friendly guide with:
   - How the game works
   - Function-by-function breakdown
   - Logic explanation with examples
   - Programming concepts used

3. **VIVA_QUESTIONS.md** - Complete viva preparation with:
   - 20+ common questions and answers
   - Technical concept explanations
   - Sample viva dialogue
   - Preparation checklist

4. **SAMPLE_OUTPUT.txt** - Example game sessions showing:
   - Complete winning game
   - Invalid move handling
   - Quit functionality

## 🧠 Key Concepts Demonstrated

### Data Structures
- 2D Arrays (Matrix)
- Pass by reference

### Algorithms
- State-space search
- Win condition checking
- Boundary validation

### Programming Techniques
- Modular function design
- User input handling
- Game loop implementation
- Screen clearing and formatting

## 🎓 Educational Value

This project is ideal for:
- Learning C++ basics
- Understanding 2D arrays
- Implementing game logic
- Practicing function design
- Building problem-solving skills

**Difficulty Level:** Beginner to Intermediate

## 📊 Technical Specifications

| Aspect | Details |
|--------|---------|
| **Language** | C++ |
| **Type** | Console Application |
| **Grid Size** | 3×3 |
| **Input Method** | Keyboard (_getch()) |
| **Platform** | Windows (easily portable) |
| **Dependencies** | Standard C++ libraries |

## 🔧 Functions Overview

| Function | Purpose |
|----------|---------|
| `main()` | Game loop and control flow |
| `initializePuzzle()` | Set up initial puzzle state |
| `displayPuzzle()` | Render puzzle to console |
| `findEmptyPosition()` | Locate empty space |
| `moveTile()` | Execute player move |
| `checkWin()` | Verify win condition |
| `displayInstructions()` | Show game rules |
| `displayWinMessage()` | Congratulate player |

## 🚀 Possible Enhancements

1. **Random Puzzle Generation** - Generate solvable random puzzles
2. **AI Solver** - Implement A* algorithm
3. **Difficulty Levels** - Easy, Medium, Hard configurations
4. **Timer** - Track solving time
5. **Hint System** - Suggest next move
6. **Undo Feature** - Reverse last move
7. **Save/Load** - Save game progress
8. **Leaderboard** - Track best scores
9. **GUI Version** - Graphical interface using SDL/SFML
10. **Larger Puzzles** - 4×4, 5×5 variants

## 📖 How to Use This Project

### For Learning:
1. Read `EXPLANATION.md` first
2. Study the code in `src/main.cpp`
3. Compile and run the program
4. Experiment with modifications
5. Review `ALGORITHM.md` for deeper understanding

### For Mini Project Submission:
1. Compile and test the program
2. Review all documentation files
3. Prepare using `VIVA_QUESTIONS.md`
4. Understand the algorithm thoroughly
5. Be ready to explain design decisions

### For Viva Preparation:
1. Read `VIVA_QUESTIONS.md` completely
2. Practice explaining the algorithm
3. Understand time/space complexity
4. Be able to trace code execution
5. Know possible improvements

## 🐛 Known Limitations

1. **Fixed Initial State** - Not randomly generated
2. **No Undo** - Cannot reverse moves
3. **No Hints** - No move suggestions
4. **Console Only** - No graphical interface
5. **Windows-specific** - Uses `system("cls")` and `_getch()`

## 🔄 Portability Notes

To make the code cross-platform:

```cpp
// Replace system("cls") with:
#ifdef _WIN32
    system("cls");
#else
    system("clear");
#endif

// Replace _getch() with:
#ifdef _WIN32
    #include <conio.h>
    char c = _getch();
#else
    #include <termios.h>
    // Use termios for Unix-like systems
#endif
```

## 📝 License

This is an educational project created for learning purposes. Feel free to use, modify, and distribute for educational purposes.

## 👨‍💻 Author

**Student Mini Project**
- Course: C++ Programming / Data Structures
- Type: Console-based Game Application
- Difficulty: Beginner-Intermediate

## 🙏 Acknowledgments

- Classic 8-Puzzle problem from AI literature
- Inspired by traditional sliding puzzles
- Educational resource for C++ learners

## 📞 Support

For questions or issues:
1. Review the documentation in `docs/`
2. Check `VIVA_QUESTIONS.md` for common questions
3. Refer to `EXPLANATION.md` for detailed explanations

## ✅ Checklist for Submission

- [x] Complete source code with comments
- [x] Compilation instructions
- [x] Algorithm documentation
- [x] Step-by-step explanation
- [x] Viva questions and answers
- [x] Sample output
- [x] README with project overview
- [x] Proper folder structure

---

**Happy Coding! 🎮**

*This project demonstrates fundamental programming concepts and makes an excellent mini project for college coursework.*
=======
# 8-Puzzle-Game-Cpp
>>>>>>> d2274bd669e963cea00e8693fdd1281fd0461fbb
