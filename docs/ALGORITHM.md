# 8-PUZZLE GAME ALGORITHM

## Overview
The 8-Puzzle is a sliding puzzle consisting of a 3x3 grid with 8 numbered tiles and one empty space. The goal is to arrange the tiles in numerical order.

---

## Algorithm Steps

### 1. INITIALIZATION
```
START
  ├─ Declare 3x3 matrix (puzzle board)
  ├─ Initialize with solvable configuration
  ├─ Set move counter = 0
  └─ Display instructions
```

### 2. MAIN GAME LOOP
```
WHILE game is not quit:
  ├─ Clear screen
  ├─ Display current puzzle state
  ├─ Check if puzzle is solved
  │   └─ If YES: Display win message and EXIT
  ├─ Get user input (W/A/S/D/Q)
  ├─ Validate input
  ├─ Process move
  │   ├─ Find empty space position
  │   ├─ Calculate new position based on direction
  │   ├─ Check if move is valid (within bounds)
  │   └─ Swap tiles if valid
  └─ Increment move counter
END WHILE
```

### 3. MOVE LOGIC ALGORITHM
```
FUNCTION moveTile(puzzle, direction):
  ├─ Find position of empty space (row, col)
  ├─ Calculate new position:
  │   ├─ W (Up): newRow = row - 1
  │   ├─ S (Down): newRow = row + 1
  │   ├─ A (Left): newCol = col - 1
  │   └─ D (Right): newCol = col + 1
  ├─ Validate new position:
  │   └─ Check: 0 <= newRow < 3 AND 0 <= newCol < 3
  ├─ If valid:
  │   └─ Swap puzzle[row][col] with puzzle[newRow][newCol]
  └─ If invalid:
      └─ Display error message
END FUNCTION
```

### 4. WIN CHECKING ALGORITHM
```
FUNCTION checkWin(puzzle):
  ├─ Define goal state:
  │   [1][2][3]
  │   [4][5][6]
  │   [7][8][0]
  ├─ FOR each row i from 0 to 2:
  │   └─ FOR each column j from 0 to 2:
  │       ├─ IF puzzle[i][j] != goalState[i][j]:
  │       │   └─ RETURN false
  └─ RETURN true (all tiles match)
END FUNCTION
```

### 5. DISPLAY ALGORITHM
```
FUNCTION displayPuzzle(puzzle):
  ├─ Print top border
  ├─ FOR each row i from 0 to 2:
  │   ├─ Print left border
  │   ├─ FOR each column j from 0 to 2:
  │   │   ├─ IF puzzle[i][j] == 0:
  │   │   │   └─ Print empty space
  │   │   └─ ELSE:
  │   │       └─ Print number
  │   └─ Print right border
  └─ Print bottom border
END FUNCTION
```

---

## Data Structures Used

### 1. 2D Array (Matrix)
- **Type**: `int puzzle[3][3]`
- **Purpose**: Represents the game board
- **Index**: `puzzle[row][column]`
- **Values**: 0-8 (0 represents empty space)

### 2. Variables
- `emptyRow`, `emptyCol`: Track position of empty space
- `moveCount`: Count total moves made
- `move`: Store user input character

---

## Key Concepts

### 1. **Coordinate System**
```
     Col 0   Col 1   Col 2
Row 0  [0,0]  [0,1]  [0,2]
Row 1  [1,0]  [1,1]  [1,2]
Row 2  [2,0]  [2,1]  [2,2]
```

### 2. **Movement Logic**
- **W (Up)**: Empty space moves UP → Tile below slides up
- **S (Down)**: Empty space moves DOWN → Tile above slides down
- **A (Left)**: Empty space moves LEFT → Tile on right slides left
- **D (Right)**: Empty space moves RIGHT → Tile on left slides right

### 3. **Boundary Validation**
```
Valid row: 0 <= row < 3
Valid column: 0 <= column < 3
```

---

## Flowchart (Text Representation)

```
        [START]
           ↓
    [Initialize Puzzle]
           ↓
   [Display Instructions]
           ↓
    [Clear Screen] ←──────┐
           ↓               │
   [Display Puzzle]        │
           ↓               │
    [Check Win?] ─Yes→ [Display Win] → [END]
           ↓ No            │
    [Get User Input]       │
           ↓               │
    [Input = Q?] ─Yes→ [END]
           ↓ No            │
   [Valid Move?] ─No───────┤
           ↓ Yes           │
    [Move Tile]            │
           ↓               │
  [Increment Counter]      │
           ↓               │
           └───────────────┘
```

---

## Time Complexity Analysis

| Operation | Time Complexity | Explanation |
|-----------|----------------|-------------|
| Initialize Puzzle | O(n²) | n=3, fills 9 cells |
| Display Puzzle | O(n²) | Iterates through all cells |
| Find Empty Space | O(n²) | Worst case: check all cells |
| Move Tile | O(1) | Single swap operation |
| Check Win | O(n²) | Compare all cells |

**Overall**: O(n²) where n = 3 (constant time for this fixed-size puzzle)

---

## Space Complexity

- **Puzzle Board**: 3×3 = 9 integers = O(1) constant space
- **Variables**: Few integer variables = O(1)
- **Total**: O(1) constant space

---

## Solvability

Not all configurations are solvable! A configuration is solvable if:
- The number of **inversions** is even

**Inversion**: A pair of tiles (a, b) where a appears before b but a > b (excluding empty space)

**Example**:
```
Configuration: 1 2 3 4 0 5 7 8 6
Inversions: (8,6) = 1 inversion (odd) → NOT SOLVABLE

Configuration: 1 2 3 4 0 5 7 6 8
Inversions: (7,6) = 1 inversion (odd) → NOT SOLVABLE

Configuration: 1 2 3 4 5 6 7 8 0
Inversions: 0 (even) → SOLVABLE ✓
```

---

## Optimization Techniques

1. **Pre-check Solvability**: Verify configuration before starting
2. **Efficient Empty Space Tracking**: Store position instead of searching
3. **Input Validation**: Check bounds before attempting moves
4. **Screen Refresh**: Only clear screen when needed

---

## Common Pitfalls to Avoid

1. ❌ Not checking array bounds → Segmentation fault
2. ❌ Using unsolvable initial configuration → Impossible to win
3. ❌ Incorrect swap logic → Tiles disappear or duplicate
4. ❌ Not handling invalid input → Program crashes
5. ❌ Forgetting to update empty space position → Wrong moves

---

## Extensions & Improvements

1. **Random Puzzle Generation**: Generate random solvable puzzles
2. **Difficulty Levels**: Easy, Medium, Hard configurations
3. **Hint System**: Suggest next move
4. **Timer**: Track time to solve
5. **Best Score**: Save minimum moves/time
6. **AI Solver**: Implement A* algorithm to auto-solve
7. **Graphics**: Add GUI using libraries like SDL or SFML

---

## Conclusion

The 8-Puzzle game demonstrates fundamental programming concepts:
- 2D arrays and matrix manipulation
- User input handling
- Game loop design
- Algorithm implementation
- Boundary checking and validation

This makes it an excellent mini project for learning C++ and problem-solving!
