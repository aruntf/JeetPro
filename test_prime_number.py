from prime_number import PrimeChecker
import unittest

class PrimeNumberTest (unittest.TestCase):
    def test_primeNumber(self):
        assertTrue(isPrime(23))
        assertFalse(isPrime(25))