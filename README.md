# ACTR
Adaptive congestion and trust-aware routing prototype for IoT networks
# ACTR: Adaptive Congestion and Trust-Aware Routing

ACTR is a Python-based routing prototype that explores adaptive route selection in IoT networks using congestion, node trust, residual energy, and hop count.

The prototype evaluates predefined candidate paths, calculates a composite score for each path, and selects the route with the highest score.

## How It Works

ACTR considers four routing factors:

- **Congestion:** Prefers routes with less congested nodes.
- **Trust:** Considers the trust values assigned to intermediate nodes.
- **Residual Energy:** Favors nodes with more remaining energy.
- **Hop Count:** Considers the number of hops in a route.

The prototype calculates adaptive weights for these factors based on the network conditions. Each candidate route receives a composite score, and the highest-scoring route is selected.

## Network Model

The prototype evaluates three predefined candidate paths:

- `S → A → T`
- `S → B → D → T`
- `S → C → E → T`

Users can modify congestion, trust, and residual energy values for intermediate nodes to observe how route selection changes.

## Technologies Used

- Python
- NetworkX
- Matplotlib

## Getting Started

### 1. Install the dependencies

```bash
py -m pip install networkx matplotlib
```

### 2. Run the demo

```bash
py ACTR_Interactive_Demo.py
```

### 3. Experiment

Enter node conditions when prompted. The program displays the candidate route scores, selected path, network topology, and score comparison chart.

## Sample Demo Results

The following results were recorded from the original project demonstration:

| Test condition | Selected route | Score |
|---|---|---:|
| High congestion at node C | S → A → T | 0.811 |
| Low trust at node C | S → A → T | 0.816 |
| Low residual energy at node A | S → C → E → T | 0.794 |
| Combined network conditions | S → C → E → T | 0.708 |

These are prototype demonstration results, not measurements from a live IoT network.

## Project Structure

```text
ACTR/
├── ACTR_Interactive_Demo.py
├── README.md
└── screenshots/
```
## Demo Results

View the [ACTR Demo Results](ACTR_Demo_Results.pdf)
for individual test scenarios and combined network conditions.

## Limitations

- The prototype evaluates predefined candidate paths.
- Node conditions are entered manually rather than collected from a live network.
- It does not perform actual packet forwarding or live network monitoring.
- It does not implement cryptographic authentication or malicious-node detection.
- It does not measure real network performance metrics such as throughput, packet delivery ratio, or end-to-end delay.

## Future Scope

- Integrate live network monitoring.
- Extend route discovery to dynamically generated paths.
- Add packet-level simulation and performance evaluation.
- Explore stronger trust evaluation and security mechanisms.

## Project Information

**Project:** ACTR: Adaptive Congestion and Trust-Aware Routing  
**Domain:** Computer Networks  
**Developed by:** Mansi Sathavara and Soumya Bhadviya  
**Institution:** VIT Chennai
