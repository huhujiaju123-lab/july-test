# Project: july-test

## Overview
This is a Python project containing utility functions for mathematical operations. The primary focus is on implementing robust, well-validated functions with proper error handling.

## Project Structure
```
july-test/
├── example.py          # Main module with utility functions
└── CLAUDE.MD          # This file - project documentation for Claude
```

## Key Files

### example.py
Contains mathematical utility functions:
- `calculate_sum(numbers)`: Calculates the sum of a list of numbers with input validation
  - Validates input is a list or tuple
  - Validates all elements are numbers (int or float)
  - Returns 0 for empty lists
  - Raises TypeError for invalid inputs

## Development Guidelines

### Code Style
- Follow PEP 8 Python style guidelines
- Include docstrings for all functions
- Add input validation for public functions
- Use descriptive variable names

### Error Handling
- Validate inputs at function boundaries
- Raise appropriate exceptions with clear error messages
- Handle edge cases (empty lists, invalid types, etc.)

### Testing
When making changes:
1. Test with valid inputs (lists of numbers)
2. Test edge cases (empty lists, single elements)
3. Test error conditions (invalid types, non-numeric values)
4. Verify error messages are clear and helpful

## Recent Changes
- Added input validation to `calculate_sum` function
- Added type checking for input parameters
- Added handling for empty lists

## Notes for Claude
- This is a test/example repository
- Focus on code quality and proper error handling
- Maintain existing code style and patterns
- Always validate inputs for robustness
