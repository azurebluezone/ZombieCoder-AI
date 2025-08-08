#!/usr/bin/env python3
"""
ZombieCoder System Tray Tool
=============================
Provides easy access to ZombieCoder services from system tray
"""

import sys
import os
import requests
import webbrowser
import subprocess
from pathlib import Path
import tkinter as tk
from tkinter import messagebox
import threading

# Add the project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

class ZombieCoderTray:
    def __init__(self):
        self.api_url = "http://localhost:5000"
        self.admin_url = "http://localhost:3000"
        self.voice_url = "http://localhost:5001"
        
        # Create GUI
        self.root = tk.Tk()
        self.root.title("ZombieCoder System Tray")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        
        # Create menu
        self.create_menu()
        
    def create_menu(self):
        """Create the main menu"""
        # Title
        title_label = tk.Label(self.root, text="ZombieCoder Control Panel", 
                             font=("Arial", 16, "bold"))
        title_label.pack(pady=10)
        
        # Status frame
        status_frame = tk.LabelFrame(self.root, text="Server Status", padx=10, pady=10)
        status_frame.pack(fill="x", padx=10, pady=5)
        
        self.status_labels = {}
        servers = [
            ("Backend API", self.api_url),
            ("Admin Panel", self.admin_url),
            ("Voice Server", self.voice_url)
        ]
        
        for name, url in servers:
            frame = tk.Frame(status_frame)
            frame.pack(fill="x", pady=2)
            
            label = tk.Label(frame, text=f"{name}:", width=15, anchor="w")
            label.pack(side="left")
            
            status = tk.Label(frame, text="Checking...", fg="orange")
            status.pack(side="left", padx=5)
            
            self.status_labels[name] = status
        
        # Control buttons
        control_frame = tk.LabelFrame(self.root, text="Quick Actions", padx=10, pady=10)
        control_frame.pack(fill="x", padx=10, pady=5)
        
        # Start services button
        start_btn = tk.Button(control_frame, text="🚀 Start All Services", 
                            command=self.start_services, bg="green", fg="white")
        start_btn.pack(fill="x", pady=2)
        
        # Open admin panel button
        admin_btn = tk.Button(control_frame, text="🌐 Open Admin Panel", 
                            command=self.open_admin_panel, bg="blue", fg="white")
        admin_btn.pack(fill="x", pady=2)
        
        # Check status button
        status_btn = tk.Button(control_frame, text="🔍 Check Status", 
                             command=self.check_status, bg="orange", fg="white")
        status_btn.pack(fill="x", pady=2)
        
        # Chat with agent button
        chat_btn = tk.Button(control_frame, text="🤖 Chat with Agent", 
                           command=self.open_chat, bg="purple", fg="white")
        chat_btn.pack(fill="x", pady=2)
        
        # VS Code integration button
        vscode_btn = tk.Button(control_frame, text="💻 Open VS Code with Extension", 
                             command=self.open_vscode, bg="darkgreen", fg="white")
        vscode_btn.pack(fill="x", pady=2)
        
        # Cursor proxy button
        cursor_btn = tk.Button(control_frame, text="🎯 Start Cursor Proxy Server", 
                             command=self.start_cursor_proxy, bg="purple", fg="white")
        cursor_btn.pack(fill="x", pady=2)
        
        # Exit button
        exit_btn = tk.Button(control_frame, text="❌ Exit", 
                           command=self.root.quit, bg="red", fg="white")
        exit_btn.pack(fill="x", pady=2)
        
        # Info frame
        info_frame = tk.LabelFrame(self.root, text="Information", padx=10, pady=10)
        info_frame.pack(fill="x", padx=10, pady=5)
        
        info_text = """
ZombieCoder System Tray Tool

This tool allows you to:
• Start/stop ZombieCoder services
• Monitor server status
• Access admin panel
• Chat with AI agents
• Work from any folder

Services:
• Backend API: http://localhost:5000
• Admin Panel: http://localhost:3000
• Voice Server: http://localhost:5001
        """
        
        info_label = tk.Label(info_frame, text=info_text, justify="left", anchor="w")
        info_label.pack()
        
    def check_status(self):
        """Check status of all servers"""
        def check():
            servers = {
                "Backend API": self.api_url,
                "Admin Panel": self.admin_url,
                "Voice Server": self.voice_url
            }
            
            for name, url in servers.items():
                try:
                    response = requests.get(url, timeout=3)
                    if response.status_code == 200:
                        self.status_labels[name].config(text="✅ Running", fg="green")
                    else:
                        self.status_labels[name].config(text=f"⚠️ Status {response.status_code}", fg="orange")
                except requests.exceptions.RequestException:
                    self.status_labels[name].config(text="❌ Not running", fg="red")
        
        # Run in thread to avoid blocking GUI
        threading.Thread(target=check, daemon=True).start()
        
    def start_services(self):
        """Start all services"""
        try:
            script_dir = Path(__file__).parent
            start_script = script_dir / "start-background-services.bat"
            
            if start_script.exists():
                subprocess.Popen([str(start_script)], shell=True)
                messagebox.showinfo("Success", "Services started in background!")
            else:
                messagebox.showerror("Error", "Start script not found!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to start services: {e}")
            
    def open_admin_panel(self):
        """Open admin panel in browser"""
        try:
            webbrowser.open(self.admin_url)
            messagebox.showinfo("Success", f"Opening admin panel: {self.admin_url}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open admin panel: {e}")
            
    def open_chat(self):
        """Open chat interface"""
        try:
            # Open chat interface (you can customize this)
            chat_url = f"{self.admin_url}/ai-chat"
            webbrowser.open(chat_url)
            messagebox.showinfo("Success", f"Opening chat interface: {chat_url}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open chat: {e}")
            
    def open_vscode(self):
        """Open VS Code with ZombieCoder extension"""
        try:
            # Get current directory
            current_dir = os.getcwd()
            
            # Open VS Code in current directory
            subprocess.Popen(["code", current_dir])
            
            messagebox.showinfo("Success", "Opening VS Code with ZombieCoder extension!\n\nUse these shortcuts:\n- Ctrl+Shift+Z: Chat with agent\n- Ctrl+Shift+R: Code review\n- Right-click: Explain/Fix code")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open VS Code: {e}\n\nMake sure VS Code is installed and 'code' command is available in PATH")
            
    def start_cursor_proxy(self):
        """Start Cursor proxy server"""
        try:
            # Get current directory
            current_dir = os.getcwd()
            proxy_dir = os.path.join(current_dir, "scripts", "cursor-proxy")
            
            if os.path.exists(proxy_dir):
                # Start proxy server in background
                subprocess.Popen(["python", "proxy_server.py"], cwd=proxy_dir)
                
                messagebox.showinfo("Success", "Cursor Proxy Server started!\n\nProxy URL: http://localhost:11434\n\nNext steps:\n1. Configure Cursor Editor\n2. Restart Cursor\n3. Use Cursor normally - it will use local agents!")
            else:
                messagebox.showerror("Error", "Cursor proxy directory not found!\n\nMake sure you're in the correct project directory.")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to start Cursor proxy: {e}")
            
    def run(self):
        """Run the tray application"""
        # Check status on startup
        self.check_status()
        
        # Start the GUI
        self.root.mainloop()

def main():
    tray = ZombieCoderTray()
    tray.run()

if __name__ == "__main__":
    main() 