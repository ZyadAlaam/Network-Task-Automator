# Network Task Automator

A Python-based client–server application that brings network diagnostics, file operations, media transfer, document conversion, and network calculations into one graphical interface. Developed as a team project for a computer networks course, the application explores TCP socket programming and multithreaded service handling.

**Technologies:** Python · TCP/IP sockets · Threading · Tkinter · Nmap · Pillow · Matplotlib · docx2pdf

<div align="center">
  <img src="docs/screenshots/menu.png" alt="Network Task Automator main menu" width="560">
</div>

## Features

| Service | TCP port | Functionality |
|---|---:|---|
| Network statistics | 13000 | Checks local TCP port states using Nmap and returns a text report. |
| Media transfer | 13001 | Sends requested audio/video files as binary data. |
| File renaming | 13002 | Renames files on the server in response to a client request. |
| Network equations | 5050 | Computes transmission and propagation delay; the GUI adds the results to obtain total delay. |
| Network configuration | 5060 | Demonstrates DHCP-inspired sequential allocation of example IPv4 addresses; not an actual DHCP service. |
| Network alarm | 12000 | Checks the state of a specified local port. |
| Image conversion | 12001 | Converts image files between supported formats using Pillow. |
| Word to PDF | 12345 | Converts a sample Word document to PDF through Microsoft Word automation. |

## Architecture

The server listens on eight dedicated TCP sockets. Each service has an accept-loop thread, and each accepted connection is dispatched to a handler thread. The Tkinter client sends requests and presents the results; individual command-line clients demonstrate the socket protocols separately.

```mermaid
flowchart TD
    UI["Tkinter GUI"] --> TCP["TCP sockets"]
    CLI["Command-line clients"] --> TCP
    TCP --> S["Multithreaded server"]
    S --> A["Network statistics and alarm"]
    S --> B["Media transfer and renaming"]
    S --> C["Image and document conversion"]
    S --> D["IP allocation and delay calculations"]
```

### Network diagnostics

The statistics service collects local port states and saves them in a text file. The alarm interface displays the state of a selected port.

<div align="center">
  <img src="docs/screenshots/network-statistics.png" alt="Network statistics" width="390">
  <img src="docs/screenshots/network-alarm.png" alt="Network alarm" width="390">
</div>

### File and media operations

The application provides image conversion, file renaming, and media downloads through dedicated task interfaces.

<div align="center">
  <img src="docs/screenshots/image-conversion.png" alt="Image conversion" width="390">
  <img src="docs/screenshots/rename-file.png" alt="File renaming" width="390">
  <img src="docs/screenshots/audio-transfer.png" alt="Audio and video download interface" width="390">
</div>

### Network configuration and equations

The configuration service returns addresses from a predefined pool. The equations interface calculates transmission delay (`data size / bit rate`), propagation delay (`distance / signal speed`), and their sum. A separate Matplotlib experiment visualizes the relationship between the two delays.

<div align="center">
  <img src="docs/screenshots/network-configuration.png" alt="Simulated address allocation" width="390">
  <img src="docs/screenshots/network-equations.png" alt="Transmission, propagation and total delay calculations" width="390">
  <img src="docs/screenshots/network-delay-graph.png" alt="Network delay graph" width="480">
</div>

## Repository structure

```text
Network-Task-Automator/
├── Merged_Server/
│   ├── GUI/GUI.py             # Tkinter dashboard
│   ├── Merged_Server_GUI.py   # Server for the dashboard
│   ├── Merged_Server.py       # Command-line protocol variant
│   └── ...                    # Small demonstration files
├── Client_*/                  # Individual service clients
├── Clients_Configuration/     # Example configuration clients
├── Graph/                     # Separate network-delay plotting experiment
├── docs/screenshots/          # Application screenshots and plot
├── requirements.txt
└── README.md
```

## Getting started

### Prerequisites

- Python 3 on Windows with Tkinter available.
- Nmap installed separately and available on the system PATH (`python-nmap` is its Python wrapper).
- Microsoft Word installed for the Word-to-PDF feature (the server imports Windows COM support).

From the repository root, install the Python dependencies in a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### Launch the GUI

```powershell
cd Merged_Server/GUI
python GUI.py
```

The GUI starts its companion server automatically. Launch from this directory so the relative sample-file paths resolve correctly. Use `demo.mp3` or `demo.mp4` for media transfer, `Rename.txt` for renaming (use a disposable copy), `demo-image.png` for image conversion, and `Hi.docx` for Word-to-PDF conversion. Use a different output filename when converting an image. When finished, stop the server process as well as closing the GUI.

### Command-line clients

The standalone clients are intended for `Merged_Server.py`, which uses a different message format for equations and image conversion. Do not run both server variants at once. The graph scripts are a separate experiment using the same equations port, so stop the main server before starting that experiment. Their original client/server exchange and plotting logic are experimental.

## Scope

This is an educational prototype for a trusted local environment. Services bind to loopback; use only disposable example files and local or explicitly authorized network targets. The protocol does not implement authentication, encryption, comprehensive input validation, or robust message framing, and the file transfer clients assume small files. It is not intended for exposure to external networks or production use.

## Team

| Team members | Responsibilities |
|---|---|
| Zyad Shrin and Norin Hossam | Network statistics, audio/video transmission, file renaming |
| Abdelrahman El Abasiery and Mariam Hossam | Network configuration, network equations |
| Farah Atef and Habiba Abbas | Network alarm, image conversion, Word-to-PDF conversion |
| All team members | Graphical interface and graph implementation |
