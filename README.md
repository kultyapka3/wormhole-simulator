# Wormhole Simulator

A Python‑based simulator for visualizing and analyzing wormhole geometries (Einstein‑Rosen bridges) in general relativity.

![2D](screenshots/2d.jpg)
![2D](screenshots/3d.jpg)

---

## Features

- **2D cross‑section plots**: (Matplotlib) showing the embedded surface `z(r)`.
- **3D visualization**: (Plotly) of the wormhole throat.
- **Shape function analysis**: (`b(r)`) with passability checks at different radii.
- **Configurable parameters**: throat radius `r₀`, exotic matter parameter `β`, max visualization radius.
- **Console interface**: for quick runs and educational use.

---

## Technology Used

- **Python 3.7+**
- **Scientific Computing & Math**:
    - `NumPy` — numerical computations, array operations.
    - `SciPy` — numerical integration (`scipy.integrate.quad`) for the embedding function `z(r)`.
- **Visualization**:
    - `Matplotlib` — 2D plotting.
    - `Plotly` — 3D visualization.

---

## Project Structure

```
wormhole-simulator/
    ├─── screenshots/              # Screenshot images
    ├─── calculations/             # Calculations folder
    │    └─── wormhole_model.py    # Wormhole model class
    ├─── simulation/               # Simulations folder
    │    └─── simulate.py          # Simulation logic
    ├─── visualization/            # Visualizations folder
    │    └─── visual.py            # Visualization logic
    ├─── main.py                   # Main application file
    ├─── config.py                 # Configuration file
    ├─── requirements.txt          # Python dependencies
    ├─── .gitignore                # Git ignore file
    └─── README.md                 # Project documentation
```

---

## How to Run

1. **Clone the repository**:
    ```bash
    git clone https://github.com/kultyapka3/wormhole-simulator.git
    cd wormhole-simulator
    ```
   
2. **Create and activate a virtual environment:**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`
    ```
   
3. **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
   
4. **Run the simulation**:
    ```bash
    python main.py
    ```
   
---

## Customize Parameters

You can modify the `config.py` file to change the simulation parameters:
- **WORMHOLE_DEFAULTS**: adjust `r0` (throat radius), `beta` (exotic matter parameter), `r_max` 
(max visualization radius), or `num_points` (plot resolution).
- **PLOT_SETTINGS**: modify figure sizes (`figsize_2d`, `figsize_3d`) or `DPI`.
