from quantx.market.data_loader import MarketData

from quantx.pricing.black_scholes import BlackScholes
from quantx.risk.greeks import Greeks
from quantx.risk.value_at_risk import ValueAtRisk


print("========== QuantX Demo ==========")


market = MarketData("AAPL")

market.fetch_data(
    start="2020-01-01",
    end="2025-01-01"
)


price = market.current_price()
volatility = market.annualized_volatility()


print("\nMarket Data")

print(
    f"AAPL Price: ${price:.2f}"
)

print(
    f"Annual Volatility: {volatility*100:.2f}%"
)


option = BlackScholes(
    S=price,
    K=200,
    T=1,
    r=0.05,
    sigma=volatility
)


print("\nOption Pricing")

print(
    f"Call Price: ${option.call_price():.2f}"
)


risk = Greeks(
    S=price,
    K=200,
    T=1,
    r=0.05,
    sigma=volatility
)


print("\nGreeks")

print(
    f"Delta: {risk.delta():.4f}"
)

print(
    f"Gamma: {risk.gamma():.4f}"
)

print(
    f"Vega: {risk.vega():.4f}"
)


var = ValueAtRisk(
    returns=market.daily_returns(),
    portfolio_value=100000
)


print("\nPortfolio Risk")

print(
    f"95% VaR: ${var.historical_var():.2f}"
)

print(
    f"Expected Shortfall: ${var.expected_shortfall():.2f}"
)
