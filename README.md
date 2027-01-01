# Project Overview

This repository contains a TypeScript codebase that interacts with a PostgreSQL database. The core functionality, API routes, and database queries are already implemented and operational.

## Purpose

- Provide a clean and maintainable TypeScript project structure.
- Demonstrate PostgreSQL integration using modern libraries.
- Offer a foundation for further feature development.

## Getting Started

1. **Install dependencies**
   ```bash
   npm install
   ```
2. **Configure the database**
   - Ensure a PostgreSQL instance is running.
   - Copy `.env.example` to `.env` and set the appropriate connection string.
3. **Run the development server**
   ```bash
   npm run dev
   ```

## Project Structure

- `src/` – Source code (TypeScript).
- `src/routes/` – API route handlers.
- `src/db/` – Database connection and query utilities.
- `tests/` – Automated test suites (Jest).

## Contributing

Contributions are welcome. Please follow the existing coding conventions and run the test suite before submitting a pull request.

## License

This project is licensed under the MIT License.
