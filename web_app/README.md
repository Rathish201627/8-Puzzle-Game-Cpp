# 8-PUZZLE GAME - WEB APPLICATION

## 🌐 Streamlit Web Version

Interactive web-based version of the classic 8-Puzzle sliding game with a beautiful, modern UI.

---

## ✨ Features

🎮 **Interactive Gameplay**
- Click buttons to move tiles
- Keyboard arrow key support
- Smooth animations and transitions

🎨 **Beautiful UI**
- Gradient backgrounds
- Modern card-based design
- Responsive layout
- Animated win celebration

📊 **Game Statistics**
- Move counter
- Timer
- Real-time updates

💡 **Smart Features**
- Hint system
- Multiple difficulty levels (Easy, Medium, Hard)
- New game option
- Win detection with celebration

---

## 🚀 How to Run

### Step 1: Install Dependencies
```bash
cd "c:\Users\sarat\OneDrive\Desktop\New folder\8-Puzzle game\web_app"
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
streamlit run app.py
```

### Step 3: Open in Browser
The app will automatically open in your default browser at:
```
http://localhost:8501
```

---

## 🎮 How to Play

1. **Start the Game** - The puzzle loads automatically
2. **Make Moves** - Click arrow buttons or use keyboard arrows
3. **Goal** - Arrange numbers 1-8 in order with empty space at bottom-right
4. **Win** - Solve the puzzle to see celebration!

### Controls
- **⬆️ Up Arrow** - Move tile down (empty moves up)
- **⬇️ Down Arrow** - Move tile up (empty moves down)
- **⬅️ Left Arrow** - Move tile right (empty moves left)
- **➡️ Right Arrow** - Move tile left (empty moves right)

---

## 🎯 Difficulty Levels

### Easy
- 1-2 moves from solution
- Perfect for beginners

### Medium (Default)
- 4-5 moves from solution
- Balanced challenge

### Hard
- 10+ moves from solution
- For experienced players

---

## 📱 Features Overview

### Sidebar
- **Difficulty Selection** - Choose your challenge level
- **New Game Button** - Start fresh anytime
- **Statistics** - Track moves and time
- **Instructions** - Quick reference guide
- **Hint Button** - Get move suggestions

### Main Area
- **Puzzle Grid** - Interactive 3×3 board
- **Control Buttons** - Arrow buttons for moves
- **Win Message** - Celebration on completion

---

## 🎨 UI Highlights

- **Gradient Background** - Purple to violet gradient
- **Tile Design** - 3D effect with shadows
- **Hover Effects** - Interactive tile animations
- **Win Animation** - Balloons and snow effects
- **Responsive Layout** - Works on all screen sizes

---

## 💻 Technical Details

### Technologies Used
- **Streamlit** - Web framework
- **NumPy** - Array operations
- **Python 3.8+** - Programming language

### File Structure
```
web_app/
├── app.py              # Main application
├── requirements.txt    # Dependencies
└── README.md          # This file
```

---

## 🔧 Customization

### Change Colors
Edit the CSS in `app.py`:
```python
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
```

### Add More Difficulty Levels
Modify the `create_puzzle()` method in the `PuzzleGame` class.

### Change Puzzle Size
Update `self.size = 3` to create larger puzzles (requires UI adjustments).

---

## 📊 Game Logic

### Puzzle Representation
- 3×3 NumPy array
- 0 represents empty space
- Numbers 1-8 represent tiles

### Movement Logic
- Empty space swaps with adjacent tile
- Validates moves before executing
- Updates move counter on valid moves

### Win Condition
```python
Goal State:
[[1, 2, 3],
 [4, 5, 6],
 [7, 8, 0]]
```

---

## 🐛 Troubleshooting

### Port Already in Use
```bash
streamlit run app.py --server.port 8502
```

### Dependencies Not Installing
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### App Not Opening
Manually open: `http://localhost:8501`

---

## 🚀 Deployment Options

### Deploy to Streamlit Cloud
1. Push code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect repository
4. Deploy!

### Deploy to Heroku
1. Add `Procfile`:
   ```
   web: streamlit run app.py --server.port $PORT
   ```
2. Push to Heroku
3. Access via Heroku URL

---

## 📈 Future Enhancements

- [ ] Leaderboard system
- [ ] Auto-solver with A* algorithm
- [ ] Sound effects
- [ ] Dark/Light theme toggle
- [ ] Multiplayer mode
- [ ] Save/Load game state
- [ ] Achievement system
- [ ] Custom puzzle images

---

## 🎓 Educational Value

This web app demonstrates:
- **Web Development** - Streamlit framework
- **UI/UX Design** - Modern interface design
- **Game Logic** - Algorithm implementation
- **State Management** - Session state handling
- **Responsive Design** - Cross-device compatibility

---

## 📝 License

Educational project - Free to use and modify

---

## 👨‍💻 Author

Student Mini Project  
8-Puzzle Game Web Application

---

## 🙏 Acknowledgments

- Streamlit for the amazing framework
- NumPy for efficient array operations
- Classic 8-Puzzle game inspiration

---

**Enjoy playing! 🎮**
