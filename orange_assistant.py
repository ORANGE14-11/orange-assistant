#!/usr/bin/env python3
"""
🍊 Orange AI Assistant
"""

import tkinter as tk
from tkinter import scrolledtext
import datetime

class OrangeAssistant:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("🍊 Orange Assistant")
        self.window.geometry("450x600")
        self.window.configure(bg='#FF8C00')
        
        # Chat area
        self.chat = scrolledtext.ScrolledText(self.window, height=20, wrap=tk.WORD)
        self.chat.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.chat.config(state=tk.DISABLED)
        
        # Input
        self.entry = tk.Entry(self.window, font=("Arial", 12))
        self.entry.pack(fill=tk.X, padx=10, pady=5)
        self.entry.bind('<Return>', self.send)
        
        # Button
        btn = tk.Button(self.window, text="Send", command=self.send, bg='#FF6600', fg='white')
        btn.pack(pady=5)
        
        self.add_message("🍊", "Hello! I'm Orange! Type your message!")
    
    def add_message(self, sender, msg):
        self.chat.config(state=tk.NORMAL)
        self.chat.insert(tk.END, f"{sender}: {msg}\n\n")
        self.chat.see(tk.END)
        self.chat.config(state=tk.DISABLED)
    
    def send(self, event=None):
        msg = self.entry.get().strip()
        if not msg:
            return
        self.entry.delete(0, tk.END)
        self.add_message("You", msg)
        
        lower = msg.lower()
        if "hello" in lower or "hi" in lower:
            response = "Hello friend! 🍊"
        elif "time" in lower:
            response = f"It's {datetime.datetime.now().strftime('%I:%M %p')}"
        else:
            response = "I'm Orange! Ask me about time or say hello! 🍊"
        
        self.add_message("🍊", response)

if __name__ == "__main__":
    app = OrangeAssistant()
    app.window.mainloop()
