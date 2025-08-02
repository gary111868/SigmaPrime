# test_sigmaprimesec.py
"""
Tests for SigmaPrimeSec module.
"""

import unittest
from sigmaprimesec import SigmaPrimeSec

class TestSigmaPrimeSec(unittest.TestCase):
    """Test cases for SigmaPrimeSec class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = SigmaPrimeSec()
        self.assertIsInstance(instance, SigmaPrimeSec)
        
    def test_run_method(self):
        """Test the run method."""
        instance = SigmaPrimeSec()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
