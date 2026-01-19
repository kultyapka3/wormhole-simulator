import numpy as np
from calculations.wormhole_model import WormholeModel
from visualization.visual import plot_2d_section, plot_3d_plotly
import config

def run_simulation():
    print('Моделирование кротовой норы')

    # Create a model with default parameters
    model = WormholeModel(
        r0=config.WORMHOLE_DEFAULTS['r0'],
        beta=config.WORMHOLE_DEFAULTS['beta']
    )

    # Analysis of shape function
    print('1. Анализ функции формы b(r):')
    r_range = np.arange(model.r0, 3.1, 0.5)
    for r in r_range:
        b_r = model.shape_function(r)
        passable = model.is_passable(r)
        print(f'  r = {r:.1f}: b(r) = {b_r:.3f} → {"Проходимо" if passable else "Не проходимо"}')
    print()

    # 2D-section
    print('2. Построение 2D-сечения...')
    plot_2d_section(model)

    # 3D-visualization
    print('3. Построение 3D-модели (откроется в браузере)...')
    plot_3d_plotly(model)

    # Additional parameters
    print('\nПараметры модели')
    print(f'Радиус горла r₀: {model.r0}')
    print(f'Параметр β: {model.beta}')
    print(f'Максимальный радиус визуализации: {config.WORMHOLE_DEFAULTS["r_max"]}')
