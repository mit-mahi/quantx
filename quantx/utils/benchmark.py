import time

from quantx.pricing.monte_carlo import MonteCarloPricer


def benchmark_monte_carlo():

    mc = MonteCarloPricer(
        S=100,
        K=100,
        T=1,
        r=0.05,
        sigma=0.2,
        simulations=100000,
        steps=252
    )


    start = time.perf_counter()

    naive_price = mc.price_naive()

    naive_time = time.perf_counter() - start


    start = time.perf_counter()

    vectorized_price = mc.price_vectorized()

    vectorized_time = time.perf_counter() - start


    print("====== QuantX Monte Carlo Benchmark ======")

    print(
        f"Naive Price: ${naive_price:.4f}"
    )

    print(
        f"Vectorized Price: ${vectorized_price:.4f}"
    )


    print(
        f"Naive Runtime: {naive_time:.4f}s"
    )

    print(
        f"Vectorized Runtime: {vectorized_time:.4f}s"
    )

    print(
        f"Speedup: {naive_time/vectorized_time:.2f}x"
    )


if __name__ == "__main__":
    benchmark_monte_carlo()
