# Wumpus World - Advanced AI Explorer 👾💎

A high-fidelity, web-based simulation of the classic **Wumpus World** AI problem. This project features a sophisticated "Command Center" GUI, smart logical pathfinding, and smooth cinematic animations.

---

## 🚀 Live Simulation Features

- **🧠 Smart AI Logic**: The agent uses a "Safe-First" exploration algorithm. It analyzes sensory inputs (Breeze/Stench) to tag sectors as "Safe" or "Danger" and intelligently avoids hazards.
- **🏃 Smooth Movement**: Features fluid motion interpolation (LERP) between quadrants, replacing robotic teleportation with cinematic transitions.
- **🖥️ Command Center GUI**: A premium, glassmorphic dashboard design featuring:
    - **Real-time Mission Log**: Every move and discovery is tracked in a tactical console.
    - **Sensory Input Panel**: Visual alerts for Breeze and Stench sensors.
    - **Interactive Grid**: Hover over sectors to view detailed diagnostic data.
- **📊 Mission Reports**: Automatic generation of performance statistics (Steps, Efficiency) upon mission completion.

---

## 🎨 Visual Legend

| Icon | Description | tactical Role |
| :--- | :--- | :--- |
| 👾 | **Agent** | The AI explorer searching for gold. |
| 💎 | **Gold** | The primary objective. Secure to win. |
| 🕳️ | **Pit** | Fatal gravitational hazard. Must be avoided. |
| 🐲 | **Wumpus** | Deadly inhabitant. Avoid contact. |
| 🟩 | **Safe Zone** | Quadrant certified clear of threats. |
| 🟥 | **Danger Zone** | High-risk quadrant suspected of hazards. |

---

## 🛠️ Technology Stack

- **Frontend**: HTML5, CSS3 (Advanced Glassmorphism, CSS Grid)
- **Engine**: Vanilla JavaScript (ES6+)
- **Rendering**: HTML5 Canvas API (High-performance 2D rendering)
- **Typography**: Google Fonts (Outfit, JetBrains Mono)

---

## 💻 How to Run Locally

1. **Clone or Download** this repository to your local machine.
2. Open your terminal in the project directory.
3. Start a local server (recommended to avoid CORS issues with icons/fonts):
   ```bash
   python -m http.server 8000
   ```
4. Open your browser and navigate to:
   ```
   http://localhost:8000
   ```

---

## 🧪 AI Logic Implementation

The explorer uses an event-driven knowledge base to navigate:
1. **Perception**: Upon entering a cell, the agent samples Breeze/Stench data.
2. **Knowledge**: If no sensors trigger, all adjacent cells are marked as `CERTIFIED SAFE`. If sensors trigger, adjacent unvisited cells are marked as `DANGER`.
3. **Planning**: The agent prioritizes moving into unvisited `SAFE` cells. If none are available, it backtracks to the nearest visited safe sector to find a new path.
4. **Execution**: The movement is executed with a 1.2-second step cycle to allow for human observation.

---

## 📜 Documentation
A full technical report is available in the project directory as `Wumpus_World_Report.doc`.

---
*Developed by Malik Jawad's AI Assistant.*
