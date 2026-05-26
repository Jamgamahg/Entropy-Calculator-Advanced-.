import math
import random
import time
import hashlib

class StandardCalculator:
    def add(self, a, b): return a + b
    def subtract(self, a, b): return a - b
    def multiply(self, a, b): return a * b
    def divide(self, a, b): 
        return a / b if b != 0 else "Error: Division by Zero"

class AdvancedEntropyCalculator(StandardCalculator):
    """
    A calculator containing functions based on chaos theory, 
    number theory, and temporal variables.
    """

    def collatz_depth(self, n):
        """
        Returns how many steps it takes for a number to reach 1 
        via the 3n+1 conjecture. Unpredictable for large n.
        """
        n = int(abs(n))
        count = 0
        while n > 1:
            n = n // 2 if n % 2 == 0 else 3 * n + 1
            count += 1
        return count

    def logistic_chaos(self, x, iterations=10):
        """
        Uses the Logistic Map (Chaos Theory). 
        Even a tiny change in input results in a vastly different output.
        Formula: x = r * x * (1 - x)
        """
        r = 3.99  # Parameter in the chaotic regime
        # Map input to a value between 0 and 1
        val = (abs(math.sin(x))) 
        for _ in range(iterations):
            val = r * val * (1 - val)
        return round(val, 10)

    def temporal_jitter(self, a, b):
        """
        The result depends on the exact millisecond the function is called.
        Adds a 'time-tax' to the sum.
        """
        jitter = time.time() % 1
        return (a + b) + jitter

    def prime_gap(self, n):
        """
        Finds the distance to the next prime number. 
        Prime distribution is famously 'pseudorandom'.
        """
        def is_prime(num):
            if num < 2: return False
            for i in range(2, int(num**0.5) + 1):
                if num % i == 0: return False
            return True
        
        n = int(abs(n))
        start = n
        while not is_prime(n):
            n += 1
        return n - start

    def quantum_hash_sum(self, a, b):
        """
        Converts the sum into a hex hash, takes a slice, 
        and converts it back to a pseudo-float.
        """
        combined = str(a + b).encode()
        h = hashlib.sha256(combined).hexdigest()
        # Take 5 chars from the hash and convert from hex to int
        fragment = int(h[:5], 16)
        return fragment / 1000

# --- Demonstration ---

basic = StandardCalculator()
adv = AdvancedEntropyCalculator()

print("--- Standard Results ---")
print(f"Add 10, 5: {basic.add(10, 5)}")

print("\n--- Advanced 'Hard to Predict' Results ---")
val = 42
print(f"Input Value: {val}")
print(f"1. Collatz Iterations: {adv.collatz_depth(val)}")
print(f"2. Logistic Chaos Map: {adv.logistic_chaos(val)}")
print(f"3. Temporal Jitter Sum (10+5): {adv.temporal_jitter(10, 5)}")
print(f"4. Distance to Next Prime: {adv.prime_gap(val)}")
print(f"5. SHA-256 Hash Slice: {adv.quantum_hash_sum(10, 5)}")
