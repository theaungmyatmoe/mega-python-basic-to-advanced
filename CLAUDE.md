# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

This is a Python learning repository containing educational examples and exercises covering Python fundamentals, data structures, OOP, file handling, databases, and web development with FastAPI.

## Repository Structure

- **data_structures/**: Python data structure examples (lists, dictionaries, tuples, generators, comprehensions, etc.)
- **oop/**: Object-oriented programming concepts and examples
- **files/**: File I/O operations (CSV, JSON, file paths, read/write examples)
- **sqlite/**: SQLite database operations and examples
- **coroutine/**: Coroutine and async programming examples
- **static_typing/**: Type hints and static typing examples
- **functions/**: Function definitions and examples
- **scope/**: Variable scope demonstrations
- **exceptions/**: Error and exception handling examples
- **milestone_project_***: Practice projects including dice games
- **FastAPIProject/**: FastAPI web application with Jinja2 templates and static files
- **PythonFoundationPackage/**: Example package structure demonstrating Python packaging

## Running Code

Each directory contains standalone Python files that can be run directly:

```bash
python <directory>/<file>.py
```

For the FastAPI project:
```bash
cd FastAPIProject
uvicorn main:app --reload
```

## Virtual Environment

The repository uses Python virtual environments (`.venv` directories). When working in subdirectories with their own virtual environments, activate them first:

```bash
source .venv/bin/activate  # macOS/Linux
```

## Project Characteristics

- Educational codebase with example files demonstrating specific Python concepts
- Each file is typically self-contained and demonstrates a single concept
- SQLite database files (`*.db`) are used for database examples
- Some files contain inline comments explaining the concepts being demonstrated
- The repository uses Python 3 syntax and features
