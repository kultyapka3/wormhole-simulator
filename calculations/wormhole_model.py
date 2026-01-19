import numpy as np
from scipy.integrate import quad

class WormholeModel:
    def __init__(self, r0=1.0, beta=0.5):
        self.r0 = r0
        self.beta = beta

    def shape_function(self, r):
        # b(r) — function of the shape
        return self.r0 * (self.r0 / r) ** self.beta

    def embedding_integrand(self, r):
        # Integral function for immersion z(r)
        b_r = self.shape_function(r)

        return 1 / np.sqrt(r / b_r - 1)

    def embedding_function(self, r):
        # z(r) — function of immersion (numerical integration)
        if r <= self.r0:
            return 0.0

        b_r = self.shape_function(r)
        if b_r >= r:        # avoid sqrt(negative)
            return np.nan

        integral, _ = quad(self.embedding_integrand, self.r0, r)
        return integral

    def is_passable(self, r):
        # Passability test: b(r) <= r
        return self.shape_function(r) <= r
