# Huffman Coding GUI

A Python implementation of the **Huffman Coding Algorithm** with a graphical user interface (GUI) built using Tkinter. This project demonstrates both text encoding and decoding using lossless data compression.

## Features

- Calculates character frequencies using `Counter`.
- Builds a Huffman Tree using a Min Heap (`heapq`).
- Generates variable-length binary codes.
- Encodes text into binary.
- Decodes binary codes back into the original text.
- Simple and user-friendly Tkinter GUI.

## Technologies Used

- Python 3
- Tkinter
- `heapq`
- `collections.Counter`

## How to Run

1. Clone this repository:

   ```bash
   git clone https://github.com/your-username/Huffman-Coding-GUI.git
   ```

2. Open the project folder:

   ```bash
   cd Huffman-Coding-GUI
   ```

3. Run the Python file:

   ```bash
   python main.py
   ```

## How to Use

1. Enter text in the input box.
2. Click **ENCODE** to generate the binary code.
3. Click **DECODE** to reconstruct the original text.
4. Click **CLEAR** to reset the interface.

## Screenshots

![Input text](input.png)

![Encoding](encode.png)

![Decoding](decode.png)