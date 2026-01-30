#include <iostream>
#include <vector>
#include <string>
#include <cctype>

using namespace std;

// 3x3 Puzzle board
int board[3][3] = {
    {1, 2, 3},
    {4, 0, 5},
    {7, 8, 6}
};

void printBoard() {
    cout << "\n-------------\n";
    for (int i = 0; i < 3; i++) {
        cout << "| ";
        for (int j = 0; j < 3; j++) {
            if (board[i][j] == 0) cout << "  | ";
            else cout << board[i][j] << " | ";
        }
        cout << "\n-------------\n";
    }
}

bool isSolved() {
    int target[3][3] = {{1, 2, 3}, {4, 5, 6}, {7, 8, 0}};
    for (int i = 0; i < 3; i++)
        for (int j = 0; j < 3; j++)
            if (board[i][j] != target[i][j]) return false;
    return true;
}

int main() {
    int emptyR = 1, emptyC = 1; // 0 starts at (1,1)
    char move;
    int moveCount = 0;

    cout << "==========================\n";
    cout << "   8-PUZZLE GAME READY!   \n";
    cout << "==========================\n";
    cout << "Goal: Arrange numbers 1-8.\n";
    cout << "Controls: W(Up), S(Down), A(Left), D(Right), Q(Quit)\n";

    while (true) {
        printBoard();
        cout << "Moves: " << moveCount << "\n";
        
        if (isSolved()) {
            cout << "\n*** CONGRATULATIONS! ***\n";
            cout << "You solved the puzzle in " << moveCount << " moves!\n";
            break;
        }

        cout << "Enter move: ";
        cin >> move;
        move = toupper(move);

        if (move == 'Q') {
            cout << "Game Quit. Goodbye!\n";
            break;
        }

        int nextR = emptyR, nextC = emptyC;

        // Note: W moves empty space UP, meaning the tile above moves down
        if (move == 'W') nextR = emptyR - 1;
        else if (move == 'S') nextR = emptyR + 1;
        else if (move == 'A') nextC = emptyC - 1;
        else if (move == 'D') nextC = emptyC + 1;
        else {
            cout << "Invalid key! Use W, A, S, D.\n";
            continue;
        }

        if (nextR >= 0 && nextR < 3 && nextC >= 0 && nextC < 3) {
            board[emptyR][emptyC] = board[nextR][nextC];
            board[nextR][nextC] = 0;
            emptyR = nextR;
            emptyC = nextC;
            moveCount++;
        } else {
            cout << "Invalid move! Can't go outside.\n";
        }
    }

    cout << "\nPress any key to exit...";
    return 0;
}
