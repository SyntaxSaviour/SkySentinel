<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Orbitron&weight=900&size=32&pause=1000&color=00C8FF&center=true&vCenter=true&width=700&lines=🚁+SKYSENTINEL;AI+Rescue+Drone+Navigation+System;BFS+%7C+DFS+%7C+A*+Pathfinding" alt="Typing SVG" />

<br/>

![Python](https://img.shields.io/badge/Python-3.10+-00c8ff?style=for-the-badge&logo=python&logoColor=white&labelColor=020b18)
![Streamlit](https://img.shields.io/badge/Streamlit-1.x-ff4b4b?style=for-the-badge&logo=streamlit&logoColor=white&labelColor=020b18)
![NumPy](https://img.shields.io/badge/NumPy-2.x-013243?style=for-the-badge&logo=numpy&logoColor=white&labelColor=020b18)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.x-11557c?style=for-the-badge&logo=matplotlib&logoColor=white&labelColor=020b18)
![License](https://img.shields.io/badge/License-MIT-00ffaa?style=for-the-badge&labelColor=020b18)
![Status](https://img.shields.io/badge/Status-Live-00ffaa?style=for-the-badge&labelColor=020b18)

<br/>

> **An interactive AI-powered rescue drone simulation that navigates a grid environment to locate victims using BFS, DFS, and A\* search algorithms — with a stunning sci-fi visualizer.**

<br/>

[![Live Demo](https://img.shields.io/badge/🚀_LIVE_DEMO-Streamlit_Cloud-ff4b4b?style=for-the-badge&labelColor=020b18)](https://your-app-url.streamlit.app)

</div>

---

## 📸 Preview

<div align="center">

```
┌─────────────────────────────────────────────────────┐
│  🚁  SKYSENTINEL · AI RESCUE DRONE AGENT            │
│  ▸ BFS · DFS · A* PATHFINDING · GRID WORLD ENGINE  │
├──────────────┬──────────────┬───────────────────────┤
│  ALGORITHM   │  PATH LENGTH │  NODES EXPLORED       │
│    A*        │      7       │        7              │
├──────────────┴──────────────┴───────────────────────┤
│  . # . . . . . . #   🚁 = Drone Start               │
│  . . # . # . . . .   🎯 = Victim                    │
│  # # . . . # . . .   * = A* Path                   │
│  . . . . # . # . .   # = Obstacle                  │
│  # . . . . V * * *   . = Free Cell                 │
└─────────────────────────────────────────────────────┘
```

</div>

---

## ✨ Features

| Feature | Description |
|---|---|
| 🧠 **3 AI Algorithms** | Full BFS, DFS, and A\* implementations with real pathfinding |
| 🗺️ **Dynamic Grid World** | Configurable 10×25 grid with random obstacles and victim placement |
| 📊 **Live Comparison** | Side-by-side stats — path length and nodes explored for all 3 algorithms |
| 🎨 **Sci-Fi UI** | Dark HUD-style Streamlit interface with Orbitron fonts and neon accents |
| 📈 **Visual Charts** | Bar charts comparing algorithm efficiency in real time |
| ⚡ **Interactive Controls** | Adjust grid size, obstacle density, and algorithm — regenerate instantly |
| 🏆 **Winner Detection** | Automatically highlights the optimal algorithm with ★ OPTIMAL badge |

---

## 🧠 Algorithms Implemented

<details>
<summary><b>🔵 BFS — Breadth First Search</b></summary>

<br/>

- Uses a `deque` as the frontier queue (FIFO)
- Explores all neighbours level by level
- **Guarantees the shortest path**
- Higher node exploration count compared to A\*
- Returns: `(path, nodes_explored)`

</details>

<details>
<summary><b>🟠 DFS — Depth First Search</b></summary>

<br/>

- Uses a `list` as a stack (LIFO)
- Dives deep along one branch before backtracking
- **Does NOT guarantee shortest path**
- Can find paths quickly on open grids
- Returns: `(path, nodes_explored)`

</details>

<details>
<summary><b>🟢 A\* — A-Star Search</b></summary>

<br/>

- Uses `heapq` (priority queue) with `f = g + h`
- `g_cost` = steps taken so far
- `h_cost` = Manhattan distance to victim
- **Optimal AND efficient** — fewest nodes explored
- Returns: `(path, nodes_explored)`

</details>

---

## 📁 Project Structure

```
🚁 rescue-drone-agent/
│
├── 📄 algorithms.py       # BFS, DFS, A* search implementations
├── 📄 environment.py      # Grid world engine (obstacles, victim, drone)
├── 📄 main.py             # Integration layer + run_simulation()
├── 📄 app.py              # Streamlit UI (sci-fi visualizer)
└── 📄 requirements.txt    # Python dependencies
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/skysentinel.git
cd skysentinel
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the app

```bash
python -m streamlit run app.py
```

### 4. Open in browser

```
http://localhost:8501
```

---

## 🚀 How to Use

```
1. ⚙️  Set Grid Size       →  Drag the slider (10–25)
2. 🧱  Set Obstacle Density →  Lower = easier path, Higher = harder
3. 🧠  Select Algorithm     →  BFS / DFS / A*
4. ▶️  Click RUN SIMULATION →  Watch the drone find its path
5. 📊  Compare Results      →  See which algorithm wins
```

> 💡 **Tip:** Set obstacle density to ~0.20 for best results. Too high and no path can be found!

---

## 📊 Algorithm Comparison

| Algorithm | Path Optimality | Nodes Explored | Speed |
|---|---|---|---|
| **BFS** | ✅ Shortest | High | Medium |
| **DFS** | ❌ Not optimal | Medium | Fast |
| **A\*** | ✅ Shortest | **Lowest** | **Fastest** |

> A\* wins every time — it finds the shortest path while exploring the fewest nodes, thanks to the Manhattan distance heuristic.

---

## 🛠️ Tech Stack

```python
Python     3.10+   →  Core language
NumPy      2.x     →  Grid world array operations
Matplotlib 3.x     →  Grid & chart visualizations
Streamlit  1.x     →  Interactive web UI
heapq             →  A* priority queue
collections.deque →  BFS frontier queue
```

---

## 👥 Team

<div align="center">

| Member | Roll No | Role |
|---|---|---|
| **Bhoomika Poddar** | RA2411026010571 | AI Core & Algorithms |
| **Farzan Alam** | RA2411026010573 | Simulation & Integration |
| **Akshit Gaurana** | RA2411026010576 | Frontend UI & Demo |

*21CSC206T — Artificial Intelligence | SRM Institute of Science and Technology*

</div>

---

## 📜 License

```
MIT License — free to use, modify, and distribute.
```

---

<div align="center">

**Made with ❤️

*21CSC206T · Artificial Intelligence · SRM IST*

⭐ Star this repo if you found it helpful!

</div>
