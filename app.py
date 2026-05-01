from flask import Flask, send_file, jsonify, request
import random
import threading
import time

app = Flask(__name__)

# Global game state
rows, cols = 6, 6
agent = [0, 0]
pits = set()
wumpus = None
gold = None
visited = set()
safe = set()
danger = set()
inference_steps = 0
running = False
agent_thread = None

def neighbors(x, y):
    dirs = [(1,0), (-1,0), (0,1), (0,-1)]
    res = []
    for dx, dy in dirs:
        nx, ny = x+dx, y+dy
        if 0 <= nx < rows and 0 <= ny < cols:
            res.append((nx, ny))
    return res

def init_world(r, c):
    global rows, cols, agent, pits, wumpus, gold, visited, safe, danger, inference_steps, running, agent_thread
    
    # Stop any running agent
    running = False
    if agent_thread and agent_thread.is_alive():
        time.sleep(0.5)
    
    # Reset everything
    rows, cols = r, c
    agent = [0, 0]
    pits = set()
    wumpus = None
    gold = None
    visited = {(0, 0)}
    safe = {(0, 0)}
    danger = set()
    inference_steps = 0
    running = False

    # Generate pits (20% chance per cell except start)
    for i in range(rows):
        for j in range(cols):
            if (i, j) != (0, 0) and random.random() < 0.2:
                pits.add((i, j))

    # Generate wumpus
    while True:
        w = (random.randint(0, rows-1), random.randint(0, cols-1))
        if w != (0, 0) and w not in pits:
            wumpus = w
            break

    # Generate gold
    while True:
        g = (random.randint(0, rows-1), random.randint(0, cols-1))
        if g != (0, 0) and g not in pits and g != wumpus:
            gold = g
            break

def percept(x, y):
    breeze = any(n in pits for n in neighbors(x, y))
    stench = any(n == wumpus for n in neighbors(x, y))
    return breeze, stench

def update_kb(x, y):
    global inference_steps
    breeze, stench = percept(x, y)
    inference_steps += 1

    for n in neighbors(x, y):
        if not breeze and not stench:
            safe.add(n)
        else:
            if breeze or stench:
                if n not in safe:
                    danger.add(n)

def choose_move():
    # First priority: unvisited safe cells
    for s in safe:
        if s not in visited:
            return s
    
    # Second priority: unvisited neighbors that aren't in danger
    for n in neighbors(agent[0], agent[1]):
        if n not in visited and n not in danger:
            return n
    
    return None

def agent_loop():
    global agent, running, inference_steps, visited, agent_thread
    max_steps = 100  # Prevent infinite loops
    step_count = 0
    
    while running and step_count < max_steps:
        step_count += 1
        x, y = agent
        visited.add((x, y))
        update_kb(x, y)

        # Check if goal reached
        if (gold and agent[0] == gold[0] and agent[1] == gold[1]):
            running = False
            break
        
        if (wumpus and agent[0] == wumpus[0] and agent[1] == wumpus[1]):
            running = False
            break

        # Find next move
        move = choose_move()
        if move:
            agent = [move[0], move[1]]
            time.sleep(0.3)
        else:
            running = False
            break
    
    running = False

@app.route('/')
def index():
    return send_file('index.html')

@app.route('/init', methods=['POST'])
def init():
    data = request.json
    init_world(data['rows'], data['cols'])
    return jsonify({"status": "ok"})

@app.route('/start', methods=['POST'])
def start():
    global running, agent_thread
    
    if not running:
        running = True
        agent_thread = threading.Thread(target=agent_loop, daemon=True)
        agent_thread.start()
    
    return jsonify({"status": "running"})

@app.route('/stop', methods=['POST'])
def stop():
    global running
    running = False
    return jsonify({"status": "stopped"})

@app.route('/state')
def state():
    breeze, stench = percept(agent[0], agent[1])
    return jsonify({
        "rows": rows,
        "cols": cols,
        "agent": agent,
        "visited": list(visited),
        "safe": list(safe),
        "danger": list(danger),
        "pits": list(pits),
        "wumpus": wumpus,
        "gold": gold,
        "breeze": breeze,
        "stench": stench,
        "steps": inference_steps,
        "running": running
    })

if __name__ == '__main__':
    app.run(debug=True, port=5001)
