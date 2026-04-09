import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from main import run_simulation

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Rescue Drone Agent",
    page_icon="🚁",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Share+Tech+Mono&family=Rajdhani:wght@300;400;600&display=swap');

/* ── Root & Background ── */
html, body, [data-testid="stAppViewContainer"] {
    background-color: #020b18;
    color: #c8e6ff;
}
[data-testid="stAppViewContainer"] {
    background:
        radial-gradient(ellipse at 20% 20%, rgba(0,200,255,0.07) 0%, transparent 50%),
        radial-gradient(ellipse at 80% 80%, rgba(0,80,200,0.09) 0%, transparent 50%),
        #020b18;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #020d1f 0%, #010810 100%);
    border-right: 1px solid rgba(0,200,255,0.15);
}
[data-testid="stSidebar"]::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    background: repeating-linear-gradient(
        0deg,
        transparent,
        transparent 40px,
        rgba(0,200,255,0.02) 40px,
        rgba(0,200,255,0.02) 41px
    );
    pointer-events: none;
}

/* ── Typography ── */
h1, h2, h3, .orbitron {
    font-family: 'Orbitron', monospace !important;
    letter-spacing: 0.05em;
}
p, li, .stMarkdown, label, .stRadio, .stSlider {
    font-family: 'Rajdhani', sans-serif !important;
    font-size: 1.05rem;
}
code, pre, .mono {
    font-family: 'Share Tech Mono', monospace !important;
}

/* ── Header Banner ── */
.hero-banner {
    background: linear-gradient(135deg, #001428 0%, #002445 50%, #001830 100%);
    border: 1px solid rgba(0,200,255,0.3);
    border-radius: 12px;
    padding: 28px 36px;
    margin-bottom: 24px;
    position: relative;
    overflow: hidden;
}
.hero-banner::before {
    content: '';
    position: absolute;
    top: -50%; left: -50%;
    width: 200%; height: 200%;
    background: repeating-conic-gradient(
        rgba(0,200,255,0.03) 0deg, transparent 1deg,
        transparent 89deg, rgba(0,200,255,0.03) 90deg
    );
    animation: rotate 30s linear infinite;
}
@keyframes rotate { to { transform: rotate(360deg); } }
.hero-title {
    font-family: 'Orbitron', monospace;
    font-size: 2.2rem;
    font-weight: 900;
    background: linear-gradient(90deg, #00c8ff, #0080ff, #00c8ff);
    background-size: 200%;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: shimmer 3s ease-in-out infinite;
    margin: 0;
    position: relative;
}
@keyframes shimmer { 0%,100%{background-position:0%} 50%{background-position:100%} }
.hero-sub {
    font-family: 'Share Tech Mono', monospace;
    color: rgba(0,200,255,0.6);
    font-size: 0.85rem;
    margin-top: 6px;
    letter-spacing: 0.15em;
    position: relative;
}

/* ── Stat Cards ── */
.stat-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
    margin-bottom: 24px;
}
.stat-card {
    background: linear-gradient(135deg, #001428, #002040);
    border-radius: 10px;
    padding: 18px 20px;
    border: 1px solid rgba(0,200,255,0.2);
    position: relative;
    overflow: hidden;
    transition: transform 0.2s, border-color 0.2s;
}
.stat-card:hover {
    transform: translateY(-3px);
    border-color: rgba(0,200,255,0.5);
}
.stat-card::after {
    content: '';
    position: absolute;
    bottom: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, transparent, #00c8ff, transparent);
}
.stat-label {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.7rem;
    color: rgba(0,200,255,0.5);
    letter-spacing: 0.2em;
    text-transform: uppercase;
}
.stat-value {
    font-family: 'Orbitron', monospace;
    font-size: 1.8rem;
    font-weight: 700;
    color: #00c8ff;
    line-height: 1.2;
}
.stat-algo { color: #00ffaa; }
.stat-nodes { color: #ff9900; }
.stat-path { color: #00c8ff; }

/* ── Algorithm Badge ── */
.algo-badge {
    display: inline-block;
    padding: 4px 14px;
    border-radius: 20px;
    font-family: 'Orbitron', monospace;
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.1em;
}
.badge-bfs  { background: rgba(0,150,255,0.15); border: 1px solid #0096ff; color: #0096ff; }
.badge-dfs  { background: rgba(255,100,0,0.15);  border: 1px solid #ff6400; color: #ff6400; }
.badge-astar{ background: rgba(0,255,170,0.15);  border: 1px solid #00ffaa; color: #00ffaa; }

/* ── Comparison Table ── */
.comp-table {
    width: 100%;
    border-collapse: collapse;
    font-family: 'Share Tech Mono', monospace;
    margin-top: 12px;
}
.comp-table th {
    background: rgba(0,200,255,0.1);
    color: #00c8ff;
    padding: 10px 16px;
    text-align: left;
    font-size: 0.75rem;
    letter-spacing: 0.15em;
    border-bottom: 1px solid rgba(0,200,255,0.3);
}
.comp-table td {
    padding: 10px 16px;
    border-bottom: 1px solid rgba(0,200,255,0.08);
    font-size: 0.9rem;
    color: #a0d4f0;
}
.comp-table tr:hover td { background: rgba(0,200,255,0.05); }
.winner-row td { color: #00ffaa !important; }
.winner-badge {
    background: rgba(0,255,170,0.15);
    border: 1px solid #00ffaa;
    color: #00ffaa;
    border-radius: 4px;
    padding: 2px 8px;
    font-size: 0.7rem;
}

/* ── Section Headers ── */
.section-header {
    font-family: 'Orbitron', monospace;
    font-size: 0.75rem;
    letter-spacing: 0.25em;
    color: rgba(0,200,255,0.5);
    text-transform: uppercase;
    border-bottom: 1px solid rgba(0,200,255,0.15);
    padding-bottom: 8px;
    margin-bottom: 16px;
    margin-top: 8px;
}

/* ── Sidebar Styles ── */
.sidebar-logo {
    font-family: 'Orbitron', monospace;
    font-size: 1.1rem;
    font-weight: 900;
    color: #00c8ff;
    text-align: center;
    padding: 16px 0 8px;
    letter-spacing: 0.1em;
}
.sidebar-tagline {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.65rem;
    color: rgba(0,200,255,0.4);
    text-align: center;
    letter-spacing: 0.2em;
    margin-bottom: 20px;
}
.sidebar-divider {
    border: none;
    border-top: 1px solid rgba(0,200,255,0.12);
    margin: 16px 0;
}

/* ── Buttons ── */
.stButton > button {
    background: linear-gradient(135deg, #003060, #004080) !important;
    color: #00c8ff !important;
    border: 1px solid rgba(0,200,255,0.4) !important;
    border-radius: 8px !important;
    font-family: 'Orbitron', monospace !important;
    font-size: 0.75rem !important;
    letter-spacing: 0.1em !important;
    padding: 10px 20px !important;
    width: 100% !important;
    transition: all 0.2s !important;
}
.stButton > button:hover {
    background: linear-gradient(135deg, #004080, #0060a0) !important;
    border-color: #00c8ff !important;
    box-shadow: 0 0 20px rgba(0,200,255,0.3) !important;
    transform: translateY(-1px) !important;
}

/* ── Sliders & Radio ── */
.stSlider > div > div > div > div { background: #00c8ff !important; }
[data-testid="stRadio"] label {
    font-family: 'Rajdhani', sans-serif !important;
    color: #a0d4f0 !important;
    font-size: 1rem !important;
}

/* ── Alert / Info boxes ── */
.info-box {
    background: rgba(0,150,255,0.08);
    border: 1px solid rgba(0,150,255,0.25);
    border-left: 3px solid #0096ff;
    border-radius: 6px;
    padding: 12px 16px;
    font-family: 'Rajdhani', sans-serif;
    color: #80c8ff;
    font-size: 0.95rem;
    margin: 10px 0;
}
.warn-box {
    background: rgba(255,100,0,0.08);
    border: 1px solid rgba(255,100,0,0.25);
    border-left: 3px solid #ff6400;
    border-radius: 6px;
    padding: 12px 16px;
    font-family: 'Rajdhani', sans-serif;
    color: #ffb080;
    font-size: 0.95rem;
    margin: 10px 0;
}
.success-box {
    background: rgba(0,255,170,0.08);
    border: 1px solid rgba(0,255,170,0.25);
    border-left: 3px solid #00ffaa;
    border-radius: 6px;
    padding: 12px 16px;
    font-family: 'Rajdhani', sans-serif;
    color: #80ffcc;
    font-size: 0.95rem;
    margin: 10px 0;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #010810; }
::-webkit-scrollbar-thumb { background: rgba(0,200,255,0.3); border-radius: 3px; }
</style>
""", unsafe_allow_html=True)


# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="sidebar-logo">🚁 RESCUE DRONE</div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-tagline">AI SEARCH ALGORITHM SIMULATOR</div>', unsafe_allow_html=True)
    st.markdown('<hr class="sidebar-divider">', unsafe_allow_html=True)

    st.markdown('<div class="section-header">⚙ GRID CONFIGURATION</div>', unsafe_allow_html=True)
    grid_size = st.slider("Grid Size", min_value=10, max_value=25, value=15, step=1)
    obstacle_density = st.slider("Obstacle Density", min_value=0.1, max_value=0.4, value=0.2, step=0.05,
                                  format="%.2f")

    st.markdown('<hr class="sidebar-divider">', unsafe_allow_html=True)
    st.markdown('<div class="section-header">🧠 ALGORITHM SELECT</div>', unsafe_allow_html=True)
    algo = st.radio("Choose Algorithm to Highlight",
                    ["BFS — Breadth First Search",
                     "DFS — Depth First Search",
                     "A* — A-Star Search"],
                    index=2)

    st.markdown('<hr class="sidebar-divider">', unsafe_allow_html=True)
    generate_btn = st.button("⟳  GENERATE NEW MAP")
    run_btn      = st.button("▶  RUN SIMULATION")

    st.markdown('<hr class="sidebar-divider">', unsafe_allow_html=True)
    st.markdown("""
    <div style="font-family:'Share Tech Mono',monospace; font-size:0.65rem;
                color:rgba(0,200,255,0.3); line-height:1.8;">
    🟦 BLUE &nbsp;&nbsp; Drone Start<br>
    🟥 RED &nbsp;&nbsp;&nbsp; Victim<br>
    🟩 GREEN &nbsp; Optimal Path<br>
    ⬛ BLACK &nbsp; Obstacle<br>
    ⬜ WHITE &nbsp; Free Cell
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<hr class="sidebar-divider">', unsafe_allow_html=True)
    st.markdown("""
    <div style="font-family:'Share Tech Mono',monospace; font-size:0.6rem;
                color:rgba(0,200,255,0.2); text-align:center;">
    21CSC206T · AI PROJECT<br>
    TEAM 571 | 573 | 576
    </div>
    """, unsafe_allow_html=True)


# ── Session State ─────────────────────────────────────────────────────────────
if 'results' not in st.session_state:
    st.session_state.results = None
if 'ran' not in st.session_state:
    st.session_state.ran = False

if generate_btn or run_btn:
    with st.spinner("🛰  Running simulation..."):
        st.session_state.results = run_simulation(
            size=grid_size,
            obstacle_density=obstacle_density
        )
    st.session_state.ran = True


# ── Hero Banner ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-banner">
    <div class="hero-title">🚁 AI RESCUE DRONE AGENT</div>
    <div class="hero-sub">▸ PROTOTYPE SIMULATION · BFS · DFS · A* PATHFINDING · GRID WORLD ENGINE</div>
</div>
""", unsafe_allow_html=True)


# ── Main Content ──────────────────────────────────────────────────────────────
if not st.session_state.ran or st.session_state.results is None:
    st.markdown("""
    <div class="info-box">
    ◈ &nbsp; Configure the grid settings in the sidebar, then click
    <strong>RUN SIMULATION</strong> to launch the drone search.
    </div>
    """, unsafe_allow_html=True)

    # Show a teaser grid
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
        <div style="text-align:center; padding: 60px 20px;">
            <div style="font-size:5rem; margin-bottom:16px;">🚁</div>
            <div style="font-family:'Orbitron',monospace; color:rgba(0,200,255,0.4);
                        font-size:0.9rem; letter-spacing:0.2em;">
                AWAITING MISSION PARAMETERS
            </div>
            <div style="font-family:'Share Tech Mono',monospace;
                        color:rgba(0,200,255,0.2); font-size:0.7rem; margin-top:8px;">
                Press RUN SIMULATION to begin
            </div>
        </div>
        """, unsafe_allow_html=True)

else:
    results   = st.session_state.results
    stats     = results['stats']
    paths     = results['paths']
    grid_obj  = results['grid']
    start     = results['start']
    goal      = results['goal']

    algo_key = 'bfs' if 'BFS' in algo else ('dfs' if 'DFS' in algo else 'astar')
    algo_label = {'bfs': 'BFS', 'dfs': 'DFS', 'astar': 'A*'}[algo_key]
    selected_path = paths[algo_key]

    # ── Stat Cards ──
    bfs_len   = stats['bfs']['path_len']
    dfs_len   = stats['dfs']['path_len']
    astar_len = stats['astar']['path_len']
    bfs_nodes   = stats['bfs']['nodes_explored']
    dfs_nodes   = stats['dfs']['nodes_explored']
    astar_nodes = stats['astar']['nodes_explored']

    st.markdown(f"""
    <div class="stat-grid">
        <div class="stat-card">
            <div class="stat-label">▸ Selected Algorithm</div>
            <div class="stat-value stat-algo">{algo_label}</div>
            <div style="font-family:'Share Tech Mono',monospace;font-size:0.7rem;
                        color:rgba(0,255,170,0.4);margin-top:4px;">ACTIVE MODE</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">▸ Path Length</div>
            <div class="stat-value stat-path">
                {stats[algo_key]['path_len'] if selected_path else '—'}
            </div>
            <div style="font-family:'Share Tech Mono',monospace;font-size:0.7rem;
                        color:rgba(0,200,255,0.4);margin-top:4px;">STEPS TO VICTIM</div>
        </div>
        <div class="stat-card">
            <div class="stat-label">▸ Nodes Explored</div>
            <div class="stat-value stat-nodes">{stats[algo_key]['nodes_explored']}</div>
            <div style="font-family:'Share Tech Mono',monospace;font-size:0.7rem;
                        color:rgba(255,153,0,0.4);margin-top:4px;">CELLS VISITED</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Two-column layout: Grid + Stats ──
    col_grid, col_stats = st.columns([3, 2], gap="large")

    with col_grid:
        st.markdown('<div class="section-header">🗺 MISSION GRID</div>', unsafe_allow_html=True)

        # Build colour map
        size = grid_obj.size
        display_map = grid_obj.map.copy()

        # Reset path markings
        display_map[display_map == 3] = 0

        # Colour matrix: 0=free,1=obstacle,2=victim,3=path,4=start
        cmap_data = display_map.astype(float)
        if selected_path:
            for pos in selected_path:
                if pos != goal and pos != start:
                    cmap_data[pos[0]][pos[1]] = 3.0
        cmap_data[start[0]][start[1]] = 4.0

        # Custom colormap
        from matplotlib.colors import ListedColormap
        colors_map = ['#0d1b2a', '#1a1a2e', '#ff2244', '#00ff88', '#00aaff']
        cmap = ListedColormap(colors_map)

        fig, ax = plt.subplots(figsize=(7, 7))
        fig.patch.set_facecolor('#020b18')
        ax.set_facecolor('#020b18')

        ax.imshow(cmap_data, cmap=cmap, vmin=0, vmax=4, interpolation='nearest')

        # Grid lines
        ax.set_xticks(np.arange(-0.5, size, 1), minor=True)
        ax.set_yticks(np.arange(-0.5, size, 1), minor=True)
        ax.grid(which='minor', color=(0, 0.78, 1, 0.08), linewidth=0.4)
        ax.tick_params(which='minor', size=0)

        # Annotate start & goal
        ax.text(start[1], start[0], '🚁', ha='center', va='center',
                fontsize=max(6, 120 // size), color='white')
        ax.text(goal[1], goal[0], '🎯', ha='center', va='center',
                fontsize=max(6, 120 // size), color='white')

        ax.set_xticks([])
        ax.set_yticks([])
        for spine in ax.spines.values():
            spine.set_edgecolor((0, 0.78, 1, 0.2))
            spine.set_linewidth(1)

        # Legend
        legend_elements = [
            mpatches.Patch(facecolor='#00aaff', label='Drone Start 🚁'),
            mpatches.Patch(facecolor='#ff2244', label='Victim 🎯'),
            mpatches.Patch(facecolor='#00ff88', label=f'{algo_label} Path'),
            mpatches.Patch(facecolor='#1a1a2e', label='Obstacle'),
            mpatches.Patch(facecolor='#0d1b2a', label='Free Cell'),
        ]
        legend = ax.legend(handles=legend_elements, loc='upper right',
                           framealpha=0.85, facecolor='#020b18',
                           edgecolor=(0, 0.78, 1, 0.3),
                           labelcolor='#a0d4f0',
                           prop={'family': 'monospace', 'size': 7})

        ax.set_title(f"Grid {size}×{size}  ·  Density {obstacle_density:.0%}  ·  {algo_label} Highlighted",
                     color=(0, 0.78, 1, 0.5),
                     fontsize=9, fontfamily='monospace', pad=10)

        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

        # No path warning
        if selected_path is None:
            st.markdown("""
            <div class="warn-box">
            ⚠ &nbsp; No path found for this algorithm on this grid.
            Try reducing obstacle density or generating a new map.
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="success-box">
            ✓ &nbsp; Path found! Drone reaches victim in
            <strong>{stats[algo_key]['path_len']} steps</strong>
            after exploring <strong>{stats[algo_key]['nodes_explored']} nodes</strong>.
            </div>
            """, unsafe_allow_html=True)

    with col_stats:
        st.markdown('<div class="section-header">📊 ALGORITHM COMPARISON</div>', unsafe_allow_html=True)

        # Determine winner
        valid = {k: stats[k]['path_len'] for k in ['bfs','dfs','astar']
                 if paths[k] is not None}
        winner = min(valid, key=lambda k: (valid[k], stats[k]['nodes_explored'])) if valid else None

        rows = ''
        for key, label in [('bfs','BFS'), ('dfs','DFS'), ('astar','A*')]:
            p = paths[key]
            path_len   = stats[key]['path_len']   if p else '—'
            nodes_expl = stats[key]['nodes_explored']
            badge = '<span class="winner-badge">★ OPTIMAL</span>' if key == winner else ''
            row_class  = 'winner-row' if key == winner else ''
            rows += f"""
            <tr class="{row_class}">
                <td><strong>{label}</strong> {badge}</td>
                <td>{path_len}</td>
                <td>{nodes_expl}</td>
            </tr>"""

        st.markdown(f"""
        <table class="comp-table">
            <thead>
                <tr>
                    <th>ALGORITHM</th>
                    <th>PATH LEN</th>
                    <th>NODES</th>
                </tr>
            </thead>
            <tbody>{rows}</tbody>
        </table>
        """, unsafe_allow_html=True)

        # Bar Chart
        st.markdown('<div class="section-header" style="margin-top:24px;">📈 NODES EXPLORED</div>',
                    unsafe_allow_html=True)

        fig2, ax2 = plt.subplots(figsize=(5, 2.8))
        fig2.patch.set_facecolor('#020b18')
        ax2.set_facecolor('#020b18')

        algo_names  = ['BFS', 'DFS', 'A*']
        node_counts = [stats['bfs']['nodes_explored'],
                       stats['dfs']['nodes_explored'],
                       stats['astar']['nodes_explored']]
        bar_colors  = ['#0096ff', '#ff6400', '#00ffaa']

        bars = ax2.bar(algo_names, node_counts, color=bar_colors,
                       width=0.5, zorder=3)
        for bar, val in zip(bars, node_counts):
            ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
                     str(val), ha='center', va='bottom',
                     color='white', fontsize=9, fontfamily='monospace')

        ax2.set_facecolor('#020b18')
        ax2.tick_params(colors=(0, 0.78, 1, 0.5), labelsize=9)
        ax2.spines['bottom'].set_color((0, 0.78, 1, 0.2))
        ax2.spines['left'].set_color((0, 0.78, 1, 0.2))
        ax2.spines['top'].set_visible(False)
        ax2.spines['right'].set_visible(False)
        ax2.set_ylabel('Nodes', color=(0, 0.78, 1, 0.4), fontsize=8)
        ax2.yaxis.label.set_fontfamily('monospace')
        ax2.set_axisbelow(True)
        ax2.yaxis.grid(True, color=(0, 0.78, 1, 0.07), linewidth=0.6)
        plt.tight_layout()
        st.pyplot(fig2)
        plt.close(fig2)

        # Path Length Chart
        st.markdown('<div class="section-header" style="margin-top:16px;">📏 PATH LENGTHS</div>',
                    unsafe_allow_html=True)

        fig3, ax3 = plt.subplots(figsize=(5, 2.8))
        fig3.patch.set_facecolor('#020b18')
        ax3.set_facecolor('#020b18')

        path_lengths = [stats['bfs']['path_len']   if paths['bfs']   else 0,
                        stats['dfs']['path_len']   if paths['dfs']   else 0,
                        stats['astar']['path_len'] if paths['astar'] else 0]

        bars3 = ax3.bar(algo_names, path_lengths, color=bar_colors,
                        width=0.5, zorder=3)
        for bar, val in zip(bars3, path_lengths):
            ax3.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                     str(val) if val else '—', ha='center', va='bottom',
                     color='white', fontsize=9, fontfamily='monospace')

        ax3.set_facecolor('#020b18')
        ax3.tick_params(colors=(0, 0.78, 1, 0.5), labelsize=9)
        ax3.spines['bottom'].set_color((0, 0.78, 1, 0.2))
        ax3.spines['left'].set_color((0, 0.78, 1, 0.2))
        ax3.spines['top'].set_visible(False)
        ax3.spines['right'].set_visible(False)
        ax3.set_ylabel('Steps', color=(0, 0.78, 1, 0.4), fontsize=8)
        ax3.yaxis.label.set_fontfamily('monospace')
        ax3.set_axisbelow(True)
        ax3.yaxis.grid(True, color=(0, 0.78, 1, 0.07), linewidth=0.6)
        plt.tight_layout()
        st.pyplot(fig3)
        plt.close(fig3)

        # Insight box
        if winner:
            insight_map = {
                'astar': "A* wins — it found the shortest path while exploring the fewest nodes. This is the power of the Manhattan heuristic guiding the search.",
                'bfs':   "BFS found the optimal path. A* explored fewer nodes overall — showing BFS can win on path length but A* is smarter.",
                'dfs':   "DFS found a path, but note it's likely longer. DFS trades path quality for speed on some grids.",
            }
            st.markdown(f"""
            <div class="success-box" style="margin-top:16px;">
            💡 &nbsp; {insight_map.get(winner, 'Simulation complete.')}
            </div>
            """, unsafe_allow_html=True)

    # ── Grid Coordinates ──
    st.markdown('<div class="section-header" style="margin-top:8px;">📍 MISSION COORDINATES</div>',
                unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-label">▸ Drone Start Position</div>
            <div class="stat-value" style="font-size:1.3rem;">Row {start[0]}, Col {start[1]}</div>
        </div>""", unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-label">▸ Victim Location</div>
            <div class="stat-value" style="font-size:1.3rem; color:#ff4466;">Row {goal[0]}, Col {goal[1]}</div>
        </div>""", unsafe_allow_html=True)
    with c3:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-label">▸ Grid Dimensions</div>
            <div class="stat-value" style="font-size:1.3rem; color:#00ffaa;">{grid_size} × {grid_size}</div>
        </div>""", unsafe_allow_html=True)