
import tkinter as tk
from tkinter import messagebox
import heapq
from collections import Counter


class Node:
    def __init__(self, char=None, left=None, right=None):
        self.char = char
        self.left = left
        self.right = right


class Huffman:

    def __init__(self):
        self.root = None
        self.codes = {}

    def build_tree(self, text):
        if not text:
            raise ValueError("Enter some text first!")

        heap = []
        count = 0

        frequencies = Counter(text)

        for char, freq in frequencies.items():
            heapq.heappush(
                heap,
                (freq, count, Node(char))
            )
            count += 1

        while len(heap) > 1:
            f1, _, left = heapq.heappop(heap)
            f2, _, right = heapq.heappop(heap)

            parent = Node(left=left, right=right)

            heapq.heappush(
                heap,
                (f1 + f2, count, parent)
            )
            count += 1

        self.root = heap[0][2]
        self.codes = {}

        self.generate_codes(self.root, "")

    def generate_codes(self, node, code):
        if node.char is not None:
            self.codes[node.char] = code or "0"
            return

        self.generate_codes(node.left, code + "0")
        self.generate_codes(node.right, code + "1")

    def encode(self, text):
        return "".join(self.codes[ch] for ch in text)

    def decode(self, binary):
        if not binary or any(bit not in "01" for bit in binary):
            raise ValueError("Enter a valid binary string!")

        if self.root.char is not None:
            if any(bit != "0" for bit in binary):
                raise ValueError("Invalid binary code!")
            return self.root.char * len(binary)

        result = ""
        current = self.root

        for bit in binary:
            current = current.left if bit == "0" else current.right

            if current is None:
                raise ValueError("Invalid binary code!")

            if current.char is not None:
                result += current.char
                current = self.root

        if current != self.root:
            raise ValueError("Incomplete binary code!")

        return result


# GUI

class HuffmanGUI:

    def __init__(self, root):
        self.root = root
        self.root.title("Huffman Coding - Encoding & Decoding")
        self.root.geometry("650x550")
        self.root.configure(bg="#eaf0f6")

        self.huffman = Huffman()

        tk.Label(
            root,
            text="HUFFMAN CODING",
            font=("Arial", 22, "bold"),
            bg="#243447",
            fg="white",
            pady=15
        ).pack(fill="x")

        tk.Label(
            root,
            text="Enter Text:",
            font=("Arial", 12, "bold"),
            bg="#eaf0f6"
        ).pack(pady=8)

        self.input_box = tk.Text(root, height=4, width=65)
        self.input_box.pack(padx=15)

        button_frame = tk.Frame(root, bg="#eaf0f6")
        button_frame.pack(pady=15)

        tk.Button(
            button_frame,
            text="ENCODE",
            command=self.encode,
            bg="#2878b5",
            fg="white",
            width=15
        ).pack(side="left", padx=5)

        tk.Button(
            button_frame,
            text="DECODE",
            command=self.decode,
            bg="#239b56",
            fg="white",
            width=15
        ).pack(side="left", padx=5)

        tk.Button(
            button_frame,
            text="CLEAR",
            command=self.clear,
            width=12
        ).pack(side="left", padx=5)

        tk.Label(
            root,
            text="Encoded Binary:",
            font=("Arial", 12, "bold"),
            bg="#eaf0f6"
        ).pack(pady=5)

        self.encoded_box = tk.Text(root, height=5, width=65)
        self.encoded_box.pack(padx=15)

        tk.Label(
            root,
            text="Decoded Text:",
            font=("Arial", 12, "bold"),
            bg="#eaf0f6"
        ).pack(pady=5)

        self.decoded_box = tk.Text(root, height=4, width=65)
        self.decoded_box.pack(padx=15)

        self.status = tk.Label(
            root,
            text="Ready",
            fg="green",
            bg="#eaf0f6"
        )
        self.status.pack(pady=12)

    def encode(self):
        text = self.input_box.get("1.0", "end-1c")

        if not text:
            messagebox.showwarning("Warning", "Enter some text!")
            return

        try:
            self.huffman = Huffman()
            self.huffman.build_tree(text)

            binary = self.huffman.encode(text)

            self.encoded_box.delete("1.0", "end")
            self.encoded_box.insert("1.0", binary)

            self.decoded_box.delete("1.0", "end")

            self.status.config(
                text="Encoding Successful!",
                fg="green"
            )

        except (ValueError, RecursionError) as e:
            messagebox.showerror("Error", str(e))

    def decode(self):
        binary = self.encoded_box.get("1.0", "end-1c").strip()

        if self.huffman.root is None:
            messagebox.showwarning(
                "Warning",
                "Please encode text first!"
            )
            return

        try:
            text = self.huffman.decode(binary)

            self.decoded_box.delete("1.0", "end")
            self.decoded_box.insert("1.0", text)

            self.status.config(
                text="Decoding Successful!",
                fg="green"
            )

        except ValueError as e:
            messagebox.showerror("Decoding Error", str(e))

    def clear(self):
        self.input_box.delete("1.0", "end")
        self.encoded_box.delete("1.0", "end")
        self.decoded_box.delete("1.0", "end")

        self.huffman = Huffman()

        self.status.config(text="Ready", fg="green")


if __name__ == "__main__":
    window = tk.Tk()
    app = HuffmanGUI(window)
    window.mainloop()
