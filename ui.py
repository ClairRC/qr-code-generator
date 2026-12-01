import os
import tkinter as tk
from tkinter import ttk

from PIL import Image, ImageTk

THUMB_SIZE = (80, 80)

class UI(tk.Tk):
    def __init__(self, submission_func):
        super().__init__()
        self.title("QR Code Generator")
        self.geometry("400x600")

        self._submission_func = submission_func
        self._photos = []
        self._build_top_bar()
        self._build_image_list()

    def _build_top_bar(self):
        bar = ttk.Frame(self, padding=10)
        bar.pack(fill="x")

        self.text_var = tk.StringVar()
        entry = ttk.Entry(bar, textvariable=self.text_var)
        entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        entry.bind("<Return>", lambda e: self.on_submit())

        ttk.Button(bar, text="Submit", command=self.on_submit).pack(side="right")

    def _build_image_list(self):
        outer = ttk.Frame(self, padding=(10, 0, 10, 10))
        outer.pack(fill="both", expand=True)

        # Bordered, scrollable area
        box = ttk.Frame(outer, relief="solid", borderwidth=1)
        box.pack(fill="both", expand=True)

        self.canvas = tk.Canvas(box, highlightthickness=0)
        scrollbar = ttk.Scrollbar(box, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.list_frame = ttk.Frame(self.canvas)
        window_id = self.canvas.create_window((0, 0), window=self.list_frame, anchor="nw")

        # Keep scroll region and inner width in sync
        self.list_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")),
        )
        self.canvas.bind(
            "<Configure>", lambda e: self.canvas.itemconfigure(window_id, width=e.width)
        )

    def on_submit(self):
        # Call the submission function
        text = self.text_var.get()
        self._submission_func(text)
        self.text_var.set("") # Reset the input

    def load_images(self, directory):
        for path in directory.glob("*.png"):
            if path.is_file():
                self.add_image_row(path)

    def add_image_row(self, path):
        img = Image.open(path)
        img.thumbnail(THUMB_SIZE)
        photo = ImageTk.PhotoImage(img)
        self._photos.append(photo)

        row = ttk.Frame(self.list_frame, padding=5)
        row.pack(fill="x")

        ttk.Label(row, image=photo).pack(side="left")
        ttk.Label(row, text=os.path.basename(path.stem)).pack(side="left", padx=10)
