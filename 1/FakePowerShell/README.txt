================================================================================
FAKE POWERSHELL - TOUGHBOOK 40 MK2 EMULATOR
================================================================================

A Windows PowerShell emulator with a realistic command-line interface,
designed to simulate a classified military workstation (Toughbook 40 Mk2).

================================================================================
TECHNOLOGIES
================================================================================

- Python 3.x
- Tkinter (GUI)
- ctypes (Windows app ID)

================================================================================
FEATURES
================================================================================

- Realistic PowerShell-style terminal
- Custom commands for Toughbook simulation
- Animated loading effects
- Color-coded output (path, commands, errors, etc.)
- Command history with Up arrow key
- Fake file system with directories and files

================================================================================
COMMANDS
================================================================================

Get-ComputerInfo  - Display Toughbook 40 Mk2 specifications
cls, clear        - Clear the console
dir, ls           - List files and directories
cd <path>         - Change directory
pwd               - Show current directory
mkdir <name>      - Create a directory
echo <text>       - Display text
hostname          - Show computer name
whoami            - Show current user
ipconfig          - Show network configuration
systeminfo        - Show system summary
exit              - Close PowerShell
help              - Show help message

================================================================================
SAMPLE COMMANDS
================================================================================

PS C:\Users\Hacker> Get-ComputerInfo
[*] Fetching system information... DONE

ComputerName           : TOUGHBOOK-40-MK2
WindowsVersion         : Windows 11 Pro for Workstations (24H2)
Processor              : Intel Core Ultra 7 165H (16 Cores, 22 Threads)
Memory                 : 64 GB DDR5-5600
Durability            : MIL-STD-810H, MIL-STD-461F, IP66

================================================================================
HOW TO RUN
================================================================================

python FakePowerShell.py

================================================================================
AUTHOR
================================================================================

Parham Quantum

================================================================================