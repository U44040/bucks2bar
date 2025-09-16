# bucks2bar

A simple command-line utility to convert US dollars ("bucks") to pressure units (bar).

## Installation

No installation required - just clone this repository and run the Python script.

## Usage

```bash
python3 bucks2bar.py <dollars> [options]
```

### Examples

```bash
# Convert $100 to bar at default rate (1:1)
python3 bucks2bar.py 100

# Convert $50 to bar at rate of 2.5 bar per dollar
python3 bucks2bar.py 50 --rate 2.5

# Convert with custom precision
python3 bucks2bar.py 33.333 --precision 4
```

### Options

- `--rate, -r`: Conversion rate in bar per dollar (default: 1.0)
- `--precision, -p`: Number of decimal places in output (default: 2)
- `--help, -h`: Show help message

## Testing

Run the test suite with:

```bash
python3 test_bucks2bar.py
```

## Requirements

- Python 3.6 or higher

## License

This project is provided as-is for educational and demonstration purposes.