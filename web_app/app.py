"""
8-PUZZLE GAME - STREAMLIT WEB APPLICATION
==========================================
Interactive web version of the classic 8-Puzzle sliding game
"""

import streamlit as st
import numpy as np
import time
from typing import List, Tuple, Optional

# Page configuration
st.set_page_config(
    page_title="8-Puzzle Game",
    page_icon="🎮",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Custom CSS for beautiful styling
st.markdown("""
<style>
    /* Main container styling */
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Title styling */
    .title {
        text-align: center;
        color: #ffffff;
        font-size: 3em;
        font-weight: bold;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        margin-bottom: 20px;
    }
    
    /* Puzzle tile styling */
    .tile {
        background: linear-gradient(145deg, #ffffff, #e6e6e6);
        border-radius: 15px;
        padding: 30px;
        text-align: center;
        font-size: 2.5em;
        font-weight: bold;
        color: #667eea;
        box-shadow: 5px 5px 15px rgba(0,0,0,0.3);
        cursor: pointer;
        transition: all 0.3s ease;
        margin: 5px;
    }
    
    .tile:hover {
        transform: translateY(-5px);
        box-shadow: 7px 7px 20px rgba(0,0,0,0.4);
    }
    
    .empty-tile {
        background: rgba(255,255,255,0.1);
        box-shadow: inset 2px 2px 5px rgba(0,0,0,0.2);
    }
    
    /* Stats card */
    .stats-card {
        background: rgba(255,255,255,0.95);
        border-radius: 15px;
        padding: 20px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        margin: 10px 0;
    }
    
    /* Button styling */
    .stButton>button {
        background: linear-gradient(145deg, #667eea, #764ba2);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 15px 30px;
        font-size: 1.2em;
        font-weight: bold;
        box-shadow: 0 4px 10px rgba(0,0,0,0.3);
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        transform: translateY(-3px);
        box-shadow: 0 6px 15px rgba(0,0,0,0.4);
    }
    
    /* Win message */
    .win-message {
        background: linear-gradient(145deg, #4CAF50, #45a049);
        color: white;
        padding: 30px;
        border-radius: 20px;
        text-align: center;
        font-size: 2em;
        font-weight: bold;
        box-shadow: 0 8px 25px rgba(0,0,0,0.3);
        animation: pulse 1s infinite;
    }
    
    @keyframes pulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.05); }
    }
</style>
""", unsafe_allow_html=True)

class PuzzleGame:
    """8-Puzzle Game Logic"""
    
    def __init__(self):
        self.size = 3
        self.goal_state = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 0]])
        
    def create_puzzle(self, difficulty: str = "medium") -> np.ndarray:
        """Create a solvable puzzle based on difficulty"""
        if difficulty == "easy":
            # Easy: 1-2 moves from solution
            puzzle = np.array([[1, 2, 3], [4, 5, 6], [7, 0, 8]])
        elif difficulty == "medium":
            # Medium: 4-5 moves from solution
            puzzle = np.array([[1, 2, 3], [4, 0, 5], [7, 8, 6]])
        else:  # hard
            # Hard: 10+ moves from solution
            puzzle = np.array([[8, 7, 6], [5, 4, 3], [2, 1, 0]])
        
        return puzzle
    
    def find_empty(self, puzzle: np.ndarray) -> Tuple[int, int]:
        """Find the position of empty space (0)"""
        pos = np.where(puzzle == 0)
        return int(pos[0][0]), int(pos[1][0])
    
    def is_valid_move(self, puzzle: np.ndarray, direction: str) -> bool:
        """Check if a move is valid"""
        row, col = self.find_empty(puzzle)
        
        if direction == "UP" and row > 0:
            return True
        elif direction == "DOWN" and row < 2:
            return True
        elif direction == "LEFT" and col > 0:
            return True
        elif direction == "RIGHT" and col < 2:
            return True
        return False
    
    def move(self, puzzle: np.ndarray, direction: str) -> Optional[np.ndarray]:
        """Make a move if valid"""
        if not self.is_valid_move(puzzle, direction):
            return None
        
        new_puzzle = puzzle.copy()
        row, col = self.find_empty(new_puzzle)
        
        if direction == "UP":
            new_puzzle[row][col], new_puzzle[row-1][col] = new_puzzle[row-1][col], new_puzzle[row][col]
        elif direction == "DOWN":
            new_puzzle[row][col], new_puzzle[row+1][col] = new_puzzle[row+1][col], new_puzzle[row][col]
        elif direction == "LEFT":
            new_puzzle[row][col], new_puzzle[row][col-1] = new_puzzle[row][col-1], new_puzzle[row][col]
        elif direction == "RIGHT":
            new_puzzle[row][col], new_puzzle[row][col+1] = new_puzzle[row][col+1], new_puzzle[row][col]
        
        return new_puzzle
    
    def is_solved(self, puzzle: np.ndarray) -> bool:
        """Check if puzzle is solved"""
        return np.array_equal(puzzle, self.goal_state)
    
    def get_hint(self, puzzle: np.ndarray) -> str:
        """Provide a hint for next move"""
        row, col = self.find_empty(puzzle)
        hints = []
        
        if self.is_valid_move(puzzle, "UP"):
            hints.append("Try moving UP ⬆️")
        if self.is_valid_move(puzzle, "DOWN"):
            hints.append("Try moving DOWN ⬇️")
        if self.is_valid_move(puzzle, "LEFT"):
            hints.append("Try moving LEFT ⬅️")
        if self.is_valid_move(puzzle, "RIGHT"):
            hints.append("Try moving RIGHT ➡️")
        
        return hints[0] if hints else "No moves available"

# Initialize session state
if 'game' not in st.session_state:
    st.session_state.game = PuzzleGame()
    st.session_state.puzzle = st.session_state.game.create_puzzle("medium")
    st.session_state.moves = 0
    st.session_state.start_time = time.time()
    st.session_state.game_won = False
    st.session_state.show_hint = False

def reset_game(difficulty: str = "medium"):
    """Reset the game"""
    st.session_state.puzzle = st.session_state.game.create_puzzle(difficulty)
    st.session_state.moves = 0
    st.session_state.start_time = time.time()
    st.session_state.game_won = False
    st.session_state.show_hint = False

def make_move(direction: str):
    """Make a move in the specified direction"""
    if st.session_state.game_won:
        return
    
    new_puzzle = st.session_state.game.move(st.session_state.puzzle, direction)
    if new_puzzle is not None:
        st.session_state.puzzle = new_puzzle
        st.session_state.moves += 1
        
        # Check if won
        if st.session_state.game.is_solved(st.session_state.puzzle):
            st.session_state.game_won = True
            st.balloons()

# Main UI
st.markdown('<h1 class="title">🎮 8-PUZZLE GAME 🎮</h1>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("🎯 Game Controls")
    
    # Difficulty selection
    st.subheader("Difficulty Level")
    difficulty = st.selectbox(
        "Choose difficulty:",
        ["easy", "medium", "hard"],
        index=1
    )
    
    if st.button("🔄 New Game", use_container_width=True):
        reset_game(difficulty)
        st.rerun()
    
    st.divider()
    
    # Stats
    st.subheader("📊 Statistics")
    st.metric("Moves", st.session_state.moves)
    
    elapsed_time = int(time.time() - st.session_state.start_time)
    mins, secs = divmod(elapsed_time, 60)
    st.metric("Time", f"{mins:02d}:{secs:02d}")
    
    st.divider()
    
    # Instructions
    st.subheader("📖 How to Play")
    st.markdown("""
    **Goal:** Arrange numbers 1-8 in order
    
    **Controls:**
    - Use arrow buttons to move tiles
    - Or use keyboard arrows
    - Empty space moves in opposite direction
    
    **Winning State:**
    ```
    1 2 3
    4 5 6
    7 8 _
    ```
    """)
    
    st.divider()
    
    # Hint
    if st.button("💡 Show Hint", use_container_width=True):
        st.session_state.show_hint = True
    
    if st.session_state.show_hint and not st.session_state.game_won:
        hint = st.session_state.game.get_hint(st.session_state.puzzle)
        st.info(hint)

# Main game area
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    # Win message
    if st.session_state.game_won:
        st.markdown(f"""
        <div class="win-message">
            🎉 CONGRATULATIONS! 🎉<br>
            You solved it in {st.session_state.moves} moves!<br>
            Time: {mins:02d}:{secs:02d}
        </div>
        """, unsafe_allow_html=True)
        st.snow()
    
    # Display puzzle
    st.markdown("### Current Puzzle")
    
    # Create 3x3 grid
    for i in range(3):
        cols = st.columns(3)
        for j in range(3):
            with cols[j]:
                value = st.session_state.puzzle[i][j]
                if value == 0:
                    st.markdown(
                        '<div class="tile empty-tile"></div>',
                        unsafe_allow_html=True
                    )
                else:
                    st.markdown(
                        f'<div class="tile">{value}</div>',
                        unsafe_allow_html=True
                    )
    
    st.markdown("---")
    
    # Control buttons
    st.markdown("### Move Controls")
    
    # Arrow buttons layout
    col_left, col_center, col_right = st.columns([1, 1, 1])
    
    with col_center:
        if st.button("⬆️", key="up", use_container_width=True):
            make_move("UP")
            st.rerun()
    
    col_l, col_m, col_r = st.columns([1, 1, 1])
    
    with col_l:
        if st.button("⬅️", key="left", use_container_width=True):
            make_move("LEFT")
            st.rerun()
    
    with col_m:
        st.markdown("<div style='text-align: center; font-size: 2em;'>🎯</div>", unsafe_allow_html=True)
    
    with col_r:
        if st.button("➡️", key="right", use_container_width=True):
            make_move("RIGHT")
            st.rerun()
    
    col_left2, col_center2, col_right2 = st.columns([1, 1, 1])
    
    with col_center2:
        if st.button("⬇️", key="down", use_container_width=True):
            make_move("DOWN")
            st.rerun()

# Keyboard support
st.markdown("""
<script>
document.addEventListener('keydown', function(event) {
    const key = event.key;
    if (key === 'ArrowUp') {
        document.querySelector('[data-testid="stButton"][key="up"]').click();
    } else if (key === 'ArrowDown') {
        document.querySelector('[data-testid="stButton"][key="down"]').click();
    } else if (key === 'ArrowLeft') {
        document.querySelector('[data-testid="stButton"][key="left"]').click();
    } else if (key === 'ArrowRight') {
        document.querySelector('[data-testid="stButton"][key="right"]').click();
    }
});
</script>
""", unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: white; padding: 20px;'>
    <p>🎮 8-Puzzle Game | Built with Streamlit & Python</p>
    <p>Mini Project - Interactive Web Application</p>
</div>
""", unsafe_allow_html=True)
