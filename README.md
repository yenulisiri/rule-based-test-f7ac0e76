# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
    {
        "functional_requirements": [
            "Perform basic arithmetic operations (addition, subtraction, multiplication, division)",
            "Input numbers through keyboard or on-screen buttons",
            "Display results instantly",
            "Support decimal numbers for precision",
            "Clear function to reset inputs",
            "Error handling for invalid operations (e.g., division by zero)",
            "Keyboard shortcuts for faster interaction"
        ],
        "non_functional_requirements": [
            "Performance: Near-instantaneous calculations without lag",
            "User Interface: Simple and visually clear for users of all levels",
            "Compatibility: Runs on Windows, macOS, and Linux",
            "Reliability: Handles large numbers and operations without crashes",
            "Security: Prevent unauthorized code execution",
            "Scalability: Allows for future enhancements like scientific calculations"
        ],
        "constraints": [
            "Multi-platform compatibility: Windows, macOS, Linux",
            "Lightweight and efficient design"
        ],
        "uml_entities": [
            {
                "name": "Calculator",
                "attributes": [
                    "input: number",
                    "result: number"
                ],
                "methods": [
                    "add()",
                    "subtract()",
                    "multiply()",
                    "divide()",
                    "reset()",
                    "handleError()"
                ]
            }
        ],
        "relationships": [],
        "use_cases": [
            {
                "actor": "User",
                "action": "Perform basic arithmetic operations using the calculator"
            },
            {
                "actor": "User",
                "action": "Input numbers through keyboard or on-screen buttons"
            },
            {
                "actor": "User",
                "action": "Reset inputs using the clear function"
            }
        ],
        "sequence_flow": []
    }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-f7ac0e76/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-f7ac0e76/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
