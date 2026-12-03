# PoE 2 Server Monitor (ICMP Checker)

A lightweight, multi-threaded Python utility designed to monitor the availability and latency of Path of Exile 2 server endpoints in real-time using ICMP (ping).

## 🚀 Features

*   **Real-time Monitoring:** Automatically refreshes every 30 seconds.
*   **Multi-threaded Execution:** Uses `ThreadPoolExecutor` to ping multiple servers simultaneously, ensuring fast and efficient checks.
*   **Visual Status Indicators:** Color-coded terminal output for quick identification of server status:
    *   🟢 **ONLINE**: Server is reachable (ICMP OK).
    *   🔴 **OFFLINE**: No response or unreachable.
    *   🟡 **INFO/TIMEOUT**: Specific error details (Timeout, Error, etc.).
*   **Latency Tracking:** Displays ping response time in milliseconds (ms).
*   **Clean UI:** Formatted table view with timestamps for easy tracking of server stability over time.

## 🛠 Technical Details

The script performs the following operations:
1.  Parses a predefined list of PoE 2 speedtest endpoints.
2.  Executes system-level `ping` commands via `subprocess`.
3.  Handles timeouts and network errors gracefully to prevent script crashes.
4.  Uses ANSI escape sequences for high-visibility terminal output.

## 📋 Prerequisites

*   **Python 3.x** installed on your system.
*   A terminal that supports ANSI colors (Windows Terminal, PowerShell, or modern CMD).

## 🚀 Installation & Running

1. **Clone the repository:**
   ```bash
   git clone https://github.com/WilMember/poe2checker.git
   cd poe2checker
   ```

2. **Run the script directly:**
   ```bash
   python poe2checker.py
   ```

## 📦 Build Instructions (Creating an Executable)

If you want to distribute this tool as a standalone `.exe` file for Windows users, follow these steps using `PyInstaller`.

### 1. Install PyInstaller
First, ensure you have PyInstaller installed:
```bash
pip install pyinstaller
```

### 2. Build Standard Executable
To create a single executable file without an icon:
```bash
pyinstaller --onefile --console poe2checker.py
```

### 3. Build Executable with Custom Icon (Recommended)
To include the **Path of Exile** icon, ensure you have a file named `Path of Exile.ico` in your project folder, then run:
```bash
pyinstaller --onefile --console --icon="Path of Exile.ico" poe2checker.py
```

### 4. Locate your Build
Once the process is complete, your ready-to-use application will be located in the `dist/` directory.

| Flag | Description |
| :--- | :--- |
| `--onefile` | Bundles everything into a single `.exe` file. |
| `--console` | Ensures a terminal window opens when running the app. |
| `--icon="name.ico"` | Applies your custom icon to the executable. |

## ⚠️ Disclaimer

This tool is for monitoring purposes only. It uses ICMP packets (ping) to check connectivity and does not interact with game servers or violate any Terms of Service. Use it responsibly.