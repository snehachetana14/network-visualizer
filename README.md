# 🕵️‍♀️ Network Visualizer - Cybersecurity Project

This project monitors **real-time network connections** on your system and color-codes them:
- 🟢 **ESTABLISHED** → Active, trusted connections  
- 🟡 **LISTEN / NONE** → Waiting or local services  
- 🔴 **CLOSE_WAIT / TIME_WAIT** → Possibly suspicious or inactive  

### ⚙️ How to Run
1. Open VSCode terminal
2. Activate virtual environment:
3. Run:

### 💡 How It Works
It uses:
- `psutil` → to list processes and sockets  
- `colorama` → to color output  
- `prettytable` → to format clean output  

You can use it to **see which apps are connecting to the internet** in real-time.


Made by: Sneha Chetana Medaramitta 
 

