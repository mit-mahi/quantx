import numpy as np


class MonteCarloPricer:
    """
    Monte Carlo option pricing engine.
    """

    def __init__(
        self,
        S,
        K,
        T,
        r,
        sigma,
        simulations=10000,
        steps=252
    ):
        self.S = S
        self.K = K
        self.T = T
        self.r = r
        self.sigma = sigma
        self.simulations = simulations
        self.steps = steps


    def price_naive(self):
        """
        Naive loop-based Monte Carlo simulation.
        """

        payoffs = []

        dt = self.T / self.steps


        for _ in range(self.simulations):

            price = self.S


            for _ in range(self.steps):

                random_move = np.random.normal()

                price *= np.exp(
                    (self.r - 0.5 * self.sigma ** 2) * dt
                    +
                    self.sigma * np.sqrt(dt) * random_move
                )


            payoffs.append(
                max(price - self.K, 0)
            )


        return (
            np.exp(-self.r * self.T)
            *
            np.mean(payoffs)
        )


    def price_vectorized(self):
        """
        Optimized vectorized Monte Carlo simulation.
        """

        dt = self.T / self.steps


        random_matrix = np.random.normal(
            size=(self.simulations, self.steps)
        )


        price_paths = self.S * np.exp(
            np.cumsum(
                (
                    self.r
                    - 0.5 * self.sigma ** 2
                )
                * dt
                +
                self.sigma
                * np.sqrt(dt)
                * random_matrix,
                axis=1
            )
        )


        final_prices = price_paths[:, -1]


        payoffs = np.maximum(
            final_prices - self.K,
            0
        )


        return (
            np.exp(-self.r * self.T)
            *
            np.mean(payoffs)
        )
