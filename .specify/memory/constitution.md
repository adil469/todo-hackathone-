<!--
Sync Impact Report:
- Version change: N/A → 1.0.0
- Added sections: All principles and sections based on user requirements
- Templates requiring updates: N/A (new file)
- Follow-up TODOs: None
-->
# In-Memory Python Console Todo App Constitution

## Core Principles

### I. Simplicity and Clarity
All code must prioritize simplicity and clarity over cleverness. Functions should have single responsibilities, variable names should be descriptive, and complex logic should be broken into smaller, understandable pieces.

### II. Console Interface
The application must provide a clear, user-friendly command-line interface. All interactions happen through console input/output with clear prompts and formatted responses for all operations.

### III. Test-First (NON-NEGOTIABLE)
All functionality must be developed using Test-Driven Development. Unit tests are written before implementation code, ensuring tests fail initially, then pass after implementation. All tests must pass before any merge.

### IV. In-Memory Storage Only
All data exists only in memory during the application session. No files, databases, or external storage systems are allowed. Data is lost when the application terminates.

### V. Deterministic Behavior
The application must exhibit consistent, predictable behavior. Operations should produce the same results given the same inputs, and state changes should be atomic and reliable.

### VI. Minimal Dependencies
The project must use minimal external dependencies. Only essential libraries that provide significant value should be included to maintain simplicity and reduce potential issues.

## Additional Constraints

Technology Stack: Python 3.8+ with UV package manager
Environment: Must run in activated UV environment
Storage: In-memory only - no files, databases, web, or AI integration
Validation: All user input must be validated gracefully with clear error messages

## Development Workflow

Code Review: All changes require peer review before merging
Testing: All new functionality must include unit tests with >80% coverage
Quality Gates: Code must pass all tests, linting, and follow style guidelines
Testing Scope: Add, list, update, delete todos functionality must be fully tested

## Governance

This constitution governs all development decisions for the In-Memory Python Console Todo App. All code must comply with these principles. Amendments require documentation of changes and approval from project maintainers. All pull requests must verify compliance with these principles.

**Version**: 1.0.0 | **Ratified**: 2026-01-01 | **Last Amended**: 2026-01-01
