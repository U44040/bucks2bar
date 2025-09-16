.PHONY: test help run

# Default target
help:
	@echo "Available targets:"
	@echo "  test    - Run the test suite"
	@echo "  run     - Run example conversion"
	@echo "  help    - Show this help message"

# Run tests
test:
	python3 test_bucks2bar.py -v

# Run example
run:
	@echo "Running example conversions:"
	@echo "$$100 at default rate:"
	python3 bucks2bar.py 100
	@echo ""
	@echo "$$50 at rate 2.5:"
	python3 bucks2bar.py 50 --rate 2.5