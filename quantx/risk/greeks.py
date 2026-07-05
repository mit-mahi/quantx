import numpy as np
from scipy.stats import norm


class Greeks:
    """
    Computes Black-Scholes option risk sensitivities.
    """

    def __init__(self, S, K, T, r, sigma):
        self.S = S
        self.K = K
        self.T = T
        self.r = r
        self.sigma = sigma


    def d1(self):
        return (
            np.log(self.S / self.K)
            + (self.r + 0.5 * self.sigma ** 2) * self.T
        ) / (
            self.sigma * np.sqrt(self.T)
        )


    def d2(self):
        return self.d1() - self.sigma * np.sqrt(self.T)


    def delta(self, option_type="call"):

        if option_type == "call":
            return norm.cdf(self.d1())

        return norm.cdf(self.d1()) - 1


    def gamma(self):

        return (
            norm.pdf(self.d1())
            /
            (self.S * self.sigma * np.sqrt(self.T))
        )


    def vega(self):

        return (
            self.S
            * norm.pdf(self.d1())
            * np.sqrt(self.T)
        ) / 100


    def theta(self, option_type="call"):

        first = (
            -self.S
            * norm.pdf(self.d1())
            * self.sigma
            /
            (2 * np.sqrt(self.T))
        )

        if option_type == "call":

            second = (
                self.r
                * self.K
                * np.exp(-self.r * self.T)
                * norm.cdf(self.d2())
            )

            return (first - second) / 365

        second = (
            self.r
            * self.K
            * np.exp(-self.r * self.T)
            * norm.cdf(-self.d2())
        )

        return (first + second) / 365


    def rho(self, option_type="call"):

        if option_type == "call":

            return (
                self.K
                * self.T
                * np.exp(-self.r * self.T)
                * norm.cdf(self.d2())
            ) / 100

        return (
            -self.K
            * self.T
            * np.exp(-self.r * self.T)
            * norm.cdf(-self.d2())
        ) / 100
