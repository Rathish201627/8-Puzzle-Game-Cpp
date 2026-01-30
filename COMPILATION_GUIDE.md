# COMPILATION GUIDE

## Quick Start

### Step 1: Open Terminal
Navigate to the project directory:
```bash
cd "c:\Users\sarat\OneDrive\Desktop\New folder\8-Puzzle game"
```

### Step 2: Compile
```bash
g++ src/main.cpp -o build/8puzzle.exe
```

### Step 3: Run
```bash
build\8puzzle.exe
```

---

## Alternative Compilation Methods

### Method 1: Using MinGW (GCC)
```bash
g++ src/main.cpp -o build/8puzzle.exe
```

### Method 2: Using Visual Studio Compiler (cl)
```bash
cl src/main.cpp /Fe:build/8puzzle.exe
```

### Method 3: Using Code::Blocks
1. Open Code::Blocks
2. Create new project → Console Application → C++
3. Replace main.cpp with our src/main.cpp
4. Build and Run (F9)

### Method 4: Using Dev-C++
1. Open Dev-C++
2. File → New → Project → Console Application
3. Replace main.cpp content
4. Execute → Compile & Run (F11)

---

## Troubleshooting

### Error: "g++ is not recognized"
**Solution**: Install MinGW or add it to PATH

### Error: "No such file or directory"
**Solution**: Create build folder first:
```bash
mkdir build
```

### Error: "Permission denied"
**Solution**: Run as administrator or check file permissions

---

## Compilation Successful! ✓

The executable has been created at:
```
build/8puzzle.exe
```

You can now run the game!
