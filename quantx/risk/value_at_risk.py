import numpy as np


class ValueAtRisk:
    """
    Historical simulation based Value-at-Risk engine.
    """

    def __init__(
        self,
        returns,
        portfolio_value
    ):
        self.returns = returns
        self.portfolio_value = portfolio_value


    def historical_var(
        self,
        confidence=0.95
    ):
        """
        Calculates historical Value-at-Risk.
        """

        losses = (
            -self.returns
            *
            self.portfolio_value
        )


        percentile = (
            confidence * 100
        )


        return np.percentile(
            losses,
            percentile
        )


    def expected_shortfall(
        self,
        confidence=0.95
    ):
        """
        Average loss beyond VaR threshold.
        """

        losses = (
            -self.returns
            *
            self.portfolio_value
        )


        var = self.historical_var(
            confidence
        )


        return losses[
            losses >= var
        ].mean().item()
