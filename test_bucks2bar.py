#!/usr/bin/env python3
"""
Tests for bucks2bar converter
"""

import unittest
import sys
import os

# Add the current directory to the path to import bucks2bar
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from bucks2bar import dollars_to_bar


class TestBucks2Bar(unittest.TestCase):
    """Test cases for the bucks2bar converter"""
    
    def test_basic_conversion(self):
        """Test basic dollar to bar conversion"""
        result = dollars_to_bar(100.0)
        self.assertEqual(result, 100.0)
    
    def test_custom_rate(self):
        """Test conversion with custom rate"""
        result = dollars_to_bar(50.0, rate=2.5)
        self.assertEqual(result, 125.0)
    
    def test_zero_dollars(self):
        """Test conversion of zero dollars"""
        result = dollars_to_bar(0.0)
        self.assertEqual(result, 0.0)
    
    def test_fractional_dollars(self):
        """Test conversion of fractional dollar amounts"""
        result = dollars_to_bar(33.333, rate=1.5)
        self.assertAlmostEqual(result, 49.9995, places=4)
    
    def test_negative_dollars_raises_error(self):
        """Test that negative dollar amounts raise ValueError"""
        with self.assertRaises(ValueError):
            dollars_to_bar(-10.0)
    
    def test_zero_rate(self):
        """Test conversion with zero rate"""
        result = dollars_to_bar(100.0, rate=0.0)
        self.assertEqual(result, 0.0)


if __name__ == '__main__':
    unittest.main()