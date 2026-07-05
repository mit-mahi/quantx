import numpy as np

from quantx.risk.greeks import Greeks
from quantx.pricing.black_scholes import BlackScholes


class DeltaHedgingSimulator:
    """
    Dynamic delta hedging simulator using option repricing.
    """

    def __init__(
        self,
        prices,
        strike,
        risk_free_rate,
        volatility,
        expiry
    ):
        self.prices = prices
        self.K = strike
        self.r = risk_free_rate
        self.sigma = volatility
        self.T = expiry


    def simulate(self):

        unhedged_changes = []

        hedged_changes = []


        previous_option_value = None

        previous_delta = 0


        for i, price in enumerate(self.prices):

            remaining_time = max(
                self.T - i / 252,
                1 / 252
            )


            option = BlackScholes(
                S=price,
                K=self.K,
                T=remaining_time,
                r=self.r,
                sigma=self.sigma
            )


            option_value = option.call_price()


            greeks = Greeks(
                S=price,
                K=self.K,
                T=remaining_time,
                r=self.r,
                sigma=self.sigma
            )


            delta = greeks.delta()


            if previous_option_value is not None:


                option_change = (
                    option_value
                    -
                    previous_option_value
                )


                stock_change = (
                    price
                    -
                    self.prices[i-1]
                )


                hedge_change = (
                    option_change
                    -
                    previous_delta
                    *
                    stock_change
                )


                unhedged_changes.append(
                    option_change
                )


                hedged_changes.append(
                    hedge_change
                )


            previous_option_value = option_value

            previous_delta = delta


        return {
            "unhedged_volatility":
                np.std(unhedged_changes),

            "hedged_volatility":
                np.std(hedged_changes),

            "risk_reduction":
                (
                    1
                    -
                    np.std(hedged_changes)
                    /
                    np.std(unhedged_changes)
                )
                * 100
        }
