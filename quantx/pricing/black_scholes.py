import numpy as np
from scipy.stats import norm


class BlackScholes:
    """
    Black-Scholes analytical option pricing model.
    """

    def __init__(self, S, K, T, r, sigma):
        self.S = S              # Current asset price
        self.K = K              # Strike price
        self.T = T              # Time to expiry (years)
        self.r = r              # Risk-free rate
        self.sigma = sigma      # Volatility


    def d1(self):
        return (
            np.log(self.S / self.K)
            + (self.r + 0.5 * self.sigma ** 2) * self.T
        ) / (
            self.sigma * np.sqrt(self.T)
        )


    def d2(self):
        return self.d1() - self.sigma * np.sqrt(self.T)


    def call_price(self):
        return (
            self.S * norm.cdf(self.d1())
            - self.K
            * np.exp(-self.r * self.T)
            * norm.cdf(self.d2())
        )


    def put_price(self):
        return (
            self.K
            * np.exp(-self.r * self.T)
            * norm.cdf(-self.d2())
            - self.S * norm.cdf(-self.d1())
        )
