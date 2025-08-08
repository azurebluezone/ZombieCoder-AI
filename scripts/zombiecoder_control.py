#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZombieCoder Control Switch
মেইন কন্ট্রোল সিস্টেম
"""

import os
import sys
import json
import time
import subprocess
import threading
import logging
import requests
from pathlib import Path
from typing import Dict, List, Optional
import tkinter as tk
from tkinter import messagebox, ttk
import webbrowser

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ZombieCoderControl:
    """ZombieCoder কন্ট্রোল ক্লাস"""
    
    def __init__(self):
        self.base_dir = Path("C:/zombiecoder")
        self.servers = {
            "main_server": {
                "name": "Main Server",
                "port": 5000,
                "command": "python server/app.py",
                "status": "stopped"
            },
            "voice_server": {
                "name": "Voice Server", 
                "port": 5001,
                "command": "python voice_server/voice_server.py",
                "status": "stopped"
            },
            "admin_panel": {
                "name": "Admin Panel",
                "port": 3000,
                "command": "npm run dev",
                "status": "stopped"
            },
            "extensions": {
                "name": "Extensions",
                "port": 3001,
                "command": "cd extensions && npm run dev", 
                "status": "stopped"
            }
        }
        self.processes = {}
        self.is_running = False
        
    def check_port(self, port: int) -> bool:
        """পোর্ট চেক করে"""
        try:
            response = requests.get(f"http://localhost:{port}", timeout=2)
            return response.status_code == 200
        except:
            return False
    
    def start_server(self, server_name: str) -> bool:
        """সার্ভার স্টার্ট করে"""
        try:
            server = self.servers[server_name]
            logger.info(f"Starting {server['name']}...")
            
            # Windows specific command
            if server_name in ["admin_panel", "extensions"]:
                # For Node.js servers, use PowerShell
                cmd = f"powershell -Command \"cd {self.base_dir}; {server['command']}\""
            else:
                # For Python servers
                cmd = f"python {server['command']}"
            
            # Start process
            process = subprocess.Popen(
                cmd,
                shell=True,
                cwd=self.base_dir,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                creationflags=subprocess.CREATE_NEW_CONSOLE
            )
            
            self.processes[server_name] = process
            server["status"] = "starting"
            
            # Wait a bit and check if it's running
            time.sleep(3)
            if self.check_port(server["port"]):
                server["status"] = "running"
                logger.info(f"✅ {server['name']} started successfully")
                return True
            else:
                server["status"] = "failed"
                logger.error(f"❌ {server['name']} failed to start")
                return False
                
        except Exception as e:
            logger.error(f"Error starting {server_name}: {e}")
            server["status"] = "failed"
            return False
    
    def stop_server(self, server_name: str) -> bool:
        """সার্ভার স্টপ করে"""
        try:
            server = self.servers[server_name]
            logger.info(f"Stopping {server['name']}...")
            
            if server_name in self.processes:
                process = self.processes[server_name]
                process.terminate()
                process.wait(timeout=5)
                del self.processes[server_name]
            
            # Kill any remaining processes on the port
            port = server["port"]
            subprocess.run(f"taskkill /f /im python.exe", shell=True, capture_output=True)
            subprocess.run(f"taskkill /f /im node.exe", shell=True, capture_output=True)
            
            server["status"] = "stopped"
            logger.info(f"✅ {server['name']} stopped")
            return True
            
        except Exception as e:
            logger.error(f"Error stopping {server_name}: {e}")
            return False
    
    def start_all_servers(self) -> bool:
        """সব সার্ভার স্টার্ট করে"""
        logger.info("🚀 Starting all ZombieCoder servers...")
        
        success_count = 0
        for server_name in self.servers:
            if self.start_server(server_name):
                success_count += 1
        
        self.is_running = success_count > 0
        logger.info(f"✅ Started {success_count}/{len(self.servers)} servers")
        return self.is_running
    
    def stop_all_servers(self) -> bool:
        """সব সার্ভার স্টপ করে"""
        logger.info("🛑 Stopping all ZombieCoder servers...")
        
        for server_name in self.servers:
            self.stop_server(server_name)
        
        self.is_running = False
        logger.info("✅ All servers stopped")
        return True
    
    def check_all_servers(self) -> Dict:
        """সব সার্ভার চেক করে"""
        status = {}
        for server_name, server in self.servers.items():
            is_running = self.check_port(server["port"])
            server["status"] = "running" if is_running else "stopped"
            status[server_name] = {
                "name": server["name"],
                "port": server["port"],
                "status": server["status"]
            }
        return status
    
    def open_browser(self, url: str):
        """ব্রাউজারে URL খোলে"""
        try:
            webbrowser.open(url)
        except Exception as e:
            logger.error(f"Error opening browser: {e}")

class ZombieCoderGUI:
    """GUI ক্লাস"""
    
    def __init__(self):
        self.control = ZombieCoderControl()
        self.root = tk.Tk()
        self.setup_gui()
        
    def setup_gui(self):
        """GUI সেটআপ করে"""
        self.root.title("ZombieCoder Control Switch")
        self.root.geometry("600x500")
        self.root.resizable(False, False)
        
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title
        title_label = ttk.Label(main_frame, text="🤖 ZombieCoder Control Switch", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Control buttons
        btn_frame = ttk.Frame(main_frame)
        btn_frame.grid(row=1, column=0, columnspan=3, pady=(0, 20))
        
        self.start_btn = ttk.Button(btn_frame, text="🚀 Start All", 
                                   command=self.start_all, style="Success.TButton")
        self.start_btn.grid(row=0, column=0, padx=5)
        
        self.stop_btn = ttk.Button(btn_frame, text="🛑 Stop All", 
                                  command=self.stop_all, style="Danger.TButton")
        self.stop_btn.grid(row=0, column=1, padx=5)
        
        self.refresh_btn = ttk.Button(btn_frame, text="🔄 Refresh", 
                                     command=self.refresh_status)
        self.refresh_btn.grid(row=0, column=2, padx=5)
        
        # Server status
        status_frame = ttk.LabelFrame(main_frame, text="Server Status", padding="10")
        status_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 20))
        
        # Create status labels
        self.status_labels = {}
        for i, (server_name, server) in enumerate(self.control.servers.items()):
            row = i // 2
            col = (i % 2) * 2
            
            # Server name
            name_label = ttk.Label(status_frame, text=server["name"], font=("Arial", 10, "bold"))
            name_label.grid(row=row, column=col, sticky=tk.W, pady=2)
            
            # Status label
            status_label = ttk.Label(status_frame, text="⏸️ Stopped", foreground="red")
            status_label.grid(row=row, column=col+1, sticky=tk.W, padx=(10, 0), pady=2)
            
            self.status_labels[server_name] = status_label
        
        # Quick access buttons
        access_frame = ttk.LabelFrame(main_frame, text="Quick Access", padding="10")
        access_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 20))
        
        ttk.Button(access_frame, text="🌐 Main Server", 
                  command=lambda: self.open_url("http://localhost:5000")).grid(row=0, column=0, padx=5)
        ttk.Button(access_frame, text="🎤 Voice Server", 
                  command=lambda: self.open_url("http://localhost:5001")).grid(row=0, column=1, padx=5)
        ttk.Button(access_frame, text="📊 Admin Panel", 
                  command=lambda: self.open_url("http://localhost:3000")).grid(row=0, column=2, padx=5)
        ttk.Button(access_frame, text="🔧 Extensions", 
                  command=lambda: self.open_url("http://localhost:3001")).grid(row=0, column=3, padx=5)
        
        # Log frame
        log_frame = ttk.LabelFrame(main_frame, text="System Log", padding="10")
        log_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        self.log_text = tk.Text(log_frame, height=8, width=70)
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Scrollbar for log
        scrollbar = ttk.Scrollbar(log_frame, orient=tk.VERTICAL, command=self.log_text.yview)
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.log_text.configure(yscrollcommand=scrollbar.set)
        
        # Configure grid weights
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(4, weight=1)
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        
        # Initial status check
        self.refresh_status()
        
        # Auto-refresh every 5 seconds
        self.root.after(5000, self.auto_refresh)
    
    def log_message(self, message: str):
        """লগ মেসেজ যোগ করে"""
        timestamp = time.strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        self.log_text.insert(tk.END, log_entry)
        self.log_text.see(tk.END)
        self.root.update()
    
    def start_all(self):
        """সব সার্ভার স্টার্ট করে"""
        self.log_message("🚀 Starting all servers...")
        
        def start_thread():
            success = self.control.start_all_servers()
            if success:
                self.log_message("✅ All servers started successfully!")
            else:
                self.log_message("❌ Some servers failed to start")
            self.refresh_status()
        
        threading.Thread(target=start_thread, daemon=True).start()
    
    def stop_all(self):
        """সব সার্ভার স্টপ করে"""
        self.log_message("🛑 Stopping all servers...")
        
        def stop_thread():
            success = self.control.stop_all_servers()
            if success:
                self.log_message("✅ All servers stopped successfully!")
            else:
                self.log_message("❌ Some servers failed to stop")
            self.refresh_status()
        
        threading.Thread(target=stop_thread, daemon=True).start()
    
    def refresh_status(self):
        """স্ট্যাটাস রিফ্রেশ করে"""
        status = self.control.check_all_servers()
        
        for server_name, server_info in status.items():
            label = self.status_labels[server_name]
            if server_info["status"] == "running":
                label.config(text="✅ Running", foreground="green")
            else:
                label.config(text="⏸️ Stopped", foreground="red")
    
    def auto_refresh(self):
        """অটো রিফ্রেশ"""
        self.refresh_status()
        self.root.after(5000, self.auto_refresh)
    
    def open_url(self, url: str):
        """URL খোলে"""
        self.control.open_browser(url)
        self.log_message(f"🌐 Opening {url}")
    
    def run(self):
        """GUI চালায়"""
        self.log_message("🤖 ZombieCoder Control Switch started")
        self.root.mainloop()

def main():
    """মেইন ফাংশন"""
    print("🤖 ZombieCoder Control Switch")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not Path("server/app.py").exists():
        print("❌ Error: Please run this script from the ZombieCoder directory")
        return
    
    # Start GUI
    app = ZombieCoderGUI()
    app.run()

if __name__ == "__main__":
    main()
