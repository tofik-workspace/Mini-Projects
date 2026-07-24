import os
import tkinter as tk
from tkinter import filedialog, messagebox

from pypdf import PdfWriter

files = []

def refresh_listbox():
    lb.delete(0, tk.END)
    for p in files:
        lb.insert(tk.END, os.path.basename(p))

def add_files():
    paths = filedialog.askopenfilenames(title="Select PDF files", filetypes=[("PDF files", "*.pdf")])
    for p in paths:
        if p not in files:
            files.append(p)
    refresh_listbox()

def remove_selected():
    sel = lb.curselection()
    if not sel:
        return
    for i in reversed(sel):
        del files[i]
    refresh_listbox()

def move_up():
    sel = lb.curselection()
    if not sel:
        return
    i = sel[0]
    if i == 0:
        return
    files[i - 1], files[i] = files[i], files[i - 1]
    refresh_listbox()
    lb.select_set(i - 1)

def move_down():
    sel = lb.curselection()
    if not sel:
        return
    i = sel[0]
    if i >= len(files) - 1:
        return
    files[i + 1], files[i] = files[i], files[i + 1]
    refresh_listbox()
    lb.select_set(i + 1)

def merge_pdfs():
    if not files:
        messagebox.showwarning("No files", "Add PDF files to merge first.")
        return
    out_path = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF files", "*.pdf")], initialfile=out_entry.get())
    if not out_path:
        return
    try:
        writer = PdfWriter()
        for p in files:
            writer.append(p)
        with open(out_path, "wb") as f:
            writer.write(f)
        messagebox.showinfo("Success", f"Merged PDF saved to:\n{out_path}")
    except Exception as e:
        messagebox.showerror("Error", str(e))


def build_ui():
    global lb, out_entry
    root = tk.Tk()
    root.title("PDF Merge")

    frame = tk.Frame(root)
    frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

    left = tk.Frame(frame)
    left.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    lb = tk.Listbox(left, selectmode=tk.EXTENDED, width=50, height=12)
    lb.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    sb = tk.Scrollbar(left, orient=tk.VERTICAL, command=lb.yview)
    sb.pack(side=tk.LEFT, fill=tk.Y)
    lb.config(yscrollcommand=sb.set)

    right = tk.Frame(frame)
    right.pack(side=tk.LEFT, padx=(8,0))

    tk.Button(right, text="Add...", width=12, command=add_files).pack(pady=2)
    tk.Button(right, text="Remove", width=12, command=remove_selected).pack(pady=2)
    tk.Button(right, text="Move Up", width=12, command=move_up).pack(pady=2)
    tk.Button(right, text="Move Down", width=12, command=move_down).pack(pady=2)

    bottom = tk.Frame(root)
    bottom.pack(padx=10, pady=(0,10), fill=tk.X)

    tk.Label(bottom, text="Output filename:").pack(side=tk.LEFT)
    out_entry = tk.Entry(bottom)
    out_entry.insert(0, "Merged.pdf")
    out_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(6,6))
    tk.Button(bottom, text="Merge", command=merge_pdfs).pack(side=tk.RIGHT)

    refresh_listbox()
    return root


if __name__ == "__main__":
    root = build_ui()
    root.mainloop()
