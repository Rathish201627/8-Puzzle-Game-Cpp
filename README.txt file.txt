#include <iostream>
using namespace std;

int puzzle[3][3] = {
    {1, 2, 3},
    {4, 0, 6},
    {7, 5, 8}
};

int goal[3][3] = {
    {1, 2, 3},
    {4, 5, 6},
    {7, 8, 0}
};

int emptyRow = 1, emptyCol = 1;

// Display puzzle
void display() {
    cout << "\n8 PUZZLE GAME\n";
    cout << "-------------\n";
    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < 3; j++) {
            if (puzzle[i][j] == 0)
                cout << "  ";
            else
                cout << puzzle[i][j] << " ";
        }
        cout << endl;
    }
}

// Check win condition
bool isWin() {
    for (int i = 0; i < 3; i++)
        for (int j = 0; j < 3; j++)
            if (puzzle[i][j] != goal[i][j])
                return false;
    return true;
}

// Move tile
void move(char ch) {
    int newRow = emptyRow;
    int newCol = emptyCol;

    if (ch == 'w') newRow++;
    if (ch == 's') newRow--;
    if (ch == 'a') newCol++;
    if (ch == 'd') newCol--;

    if (newRow >= 0 && newRow < 3 && newCol >= 0 && newCol < 3) {
        puzzle[emptyRow][emptyCol] = puzzle[newRow][newCol];
        puzzle[newRow][newCol] = 0;
        emptyRow = newRow;
        emptyCol = newCol;
    }
}

int main() {
    char choice;

    while (true) {
        display();

        if (isWin()) {
            cout << "\n🎉 YOU WON THE GAME 🎉\n";
            break;
        }

        cout << "\nControls:\n";
        cout << "w - Up | s - Down | a - Left | d - Right\n";
        cout << "Enter move: ";
        cin >> choice;

        move(choice);
    }

    return 0;
}
