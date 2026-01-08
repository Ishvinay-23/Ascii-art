# 🗿 The Rock ASCII Art Generator (Logic Only)

A Python program that generates a high-resolution ASCII portrait of Dwayne "The Rock" Johnson using **pure Python logic**—no image libraries, no external dependencies, just loops and conditions.

## 🎨 Overview

This project is an experiment in **manual data representation**. Instead of using libraries like `PIL` or `OpenCV` to convert an image to text automatically, I manually mapped the image to a grid and wrote explicit logic to render it.

The program treats the terminal as a **128 x 73 grid**. It iterates through every coordinate `(row, column)` and uses a chain of `if/elif` conditions to decide which character (shading) to print based on the coordinates.

**Why build it this way?** To practice:
* **Nested Loops:** Iterating over 2D space.
* **Conditional Logic:** Managing complex `if/elif` structures.
* **Coordinate Systems:** Thinking in X/Y axes without graphical tools.

## 🚀 How It Works

The code structure is built on two main loops:

1.  **Outer Loop (Rows):** Iterates from Row 1 to Row 73.
2.  **Inner Loop (Columns):** Iterates from Column 0 to Column 127.

Inside the inner loop, the script checks the current position and assigns a character based on visual data logic.

### Logic Snippet

```python
# Example logic for a single row (Row 7)
elif row == 7:
    if 0 <= column <= 56:
        char = " "      # Background
    elif 57 <= column <= 60:
        char = "."      # Light shading
    elif 61 <= column <= 74:
        char = ":"      # Darker shading

🛠️ Installation & Usage
Clone the Repository

Bash

git clone [https://github.com/Ishvinay-23/ascii-art-project.git](https://github.com/Ishvinay-23/ascii-art-project.git)
cd ascii-art-project
Run the Script You only need Python installed. No external packages are required.

Bash

python main.py
View the Output Make sure your terminal window is wide enough (at least 128 characters width) to see the full image without wrapping. Zoom out your terminal if necessary!

📂 Project Structure
main.py: The complete source code containing all logic rows (1-73).

README.md: Project documentation.


📝 Blog Post
I wrote a detailed blog post about the logic and learning process behind this project on Medium. 
👉 https://medium.com/@ishvinaydewangan/0bf4c4a1e1de

If you found this project interesting, feel free to give it a star! ⭐