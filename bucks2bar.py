#!/usr/bin/env python3
"""
bucks2bar - A simple converter from US dollars to pressure units (bar)

This utility converts US dollar amounts to equivalent pressure in bar units.
The conversion is based on a hypothetical rate for demonstration purposes.
"""

import argparse
import sys


def dollars_to_bar(dollars, rate=1.0):
    """
    Convert US dollars to pressure units (bar).
    
    Args:
        dollars (float): Amount in US dollars
        rate (float): Conversion rate (default: 1.0 bar per dollar)
    
    Returns:
        float: Equivalent pressure in bar
    """
    if dollars < 0:
        raise ValueError("Dollar amount cannot be negative")
    
    return dollars * rate


def main():
    parser = argparse.ArgumentParser(
        description="Convert US dollars to pressure units (bar)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s 100          # Convert $100 to bar at default rate
  %(prog)s 50 --rate 2.5   # Convert $50 to bar at rate of 2.5 bar/$
        """
    )
    
    parser.add_argument(
        'dollars',
        type=float,
        help='Amount in US dollars to convert'
    )
    
    parser.add_argument(
        '--rate', '-r',
        type=float,
        default=1.0,
        help='Conversion rate in bar per dollar (default: 1.0)'
    )
    
    parser.add_argument(
        '--precision', '-p',
        type=int,
        default=2,
        help='Number of decimal places in output (default: 2)'
    )
    
    try:
        args = parser.parse_args()
        
        if args.rate <= 0:
            print("Error: Conversion rate must be positive", file=sys.stderr)
            return 1
        
        result = dollars_to_bar(args.dollars, args.rate)
        
        print(f"${args.dollars:.2f} = {result:.{args.precision}f} bar")
        
        return 0
        
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())