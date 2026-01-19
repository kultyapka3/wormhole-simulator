import matplotlib.pyplot as plt
import plotly.graph_objects as go
import numpy as np
import config

def plot_2d_section(model, fig=None, ax=None):
    if fig is None or ax is None:
        fig, ax = plt.subplots(figsize=config.PLOT_SETTINGS['figsize_2d'], dpi=config.PLOT_SETTINGS['dpi'])

    # Visualization params
    r_max = config.PLOT_SETTINGS.get('r_max', 5.0)
    num_points = config.PLOT_SETTINGS.get('num_points', 200)

    r = np.linspace(model.r0, r_max, num_points)
    z = np.array([model.embedding_function(ri) for ri in r])

    r_full = np.concatenate([r, r[::-1]])
    z_full = np.concatenate([z, -z[::-1]])

    ax.clear()

    ax.plot(r_full, z_full, 'b-', linewidth=2, label='Сечение кротовой норы')
    ax.axvline(x=model.r0, color='r', linestyle='--', label=f'Горло (r₀ = {model.r0})')
    ax.set_xlabel('r (радиальная координата)')
    ax.set_ylabel('z (погружение)')
    ax.set_title('2D-сечение кротовой норы')
    ax.legend()
    ax.grid(True)

    ax.relim()
    ax.autoscale_view()

    if fig not in plt.get_fignums():
        plt.show()

    return fig, ax

def plot_3d_plotly(model, r_max=None, num_r=50, num_phi=100):
    # Plotly visualization
    r_max = r_max or config.WORMHOLE_DEFAULTS['r_max']

    r = np.linspace(model.r0, r_max, num_r)
    phi = np.linspace(0, 2 * np.pi, num_phi)
    R, PHI = np.meshgrid(r, phi)

    Z = np.zeros_like(R)
    for i in range(len(r)):
        for j in range(len(phi)):
            Z[j, i] = model.embedding_function(r[i])

    X = R * np.cos(PHI)
    Y = R * np.sin(PHI)

    fig = go.Figure()
    fig.add_trace(go.Surface(x=X, y=Y, z=Z, colorscale='Blues', showscale=False))
    fig.add_trace(go.Surface(x=X, y=Y, z=-Z, colorscale='Reds', showscale=False))

    fig.update_layout(
        title='3D-модель кротовой норы',
        scene=dict(xaxis_title='X', yaxis_title='Y', zaxis_title='Z'),
        width=800, height=600
    )

    fig.show()
