# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This repository is for a Brazilian names database project (nomesdb) that fetches and processes data from the IBGE (Brazilian Institute of Geography and Statistics) API containing Brazilian name statistics.

## Data Structure

The `sample.json` file contains a paginated response structure with Brazilian name statistics:
- `count`: Total number of items
- `page`: Current page number
- `totalPages`: Total number of pages available
- `items`: Array of name objects containing:
  - `nome`: The name (string)
  - `percent`: Percentage of occurrence (number)
  - `frequencia`: Frequency count (number)
  - `rank`: Ranking position (number)

## Project Setup

This project uses `uv` for Python package management with Python 3.11.

### Common Commands

```bash
# Run the main script
uv run main.py

# Add a dependency
uv add <package-name>

# Add a development dependency
uv add --dev <package-name>

# Install dependencies
uv sync

# Run Python in the project environment
uv run python <script.py>
```

## Fetching Data from IBGE API

The repository includes scripts to fetch data from the IBGE API for both first names (nomes) and surnames (sobrenomes).

### First Names (Nomes)

**API Endpoint:** `https://servicodados.ibge.gov.br/api/v3/nomes/2022/localidade/0/ranking/nome`

**Parallel Shell Script (Recommended):**
```bash
./fetch_names_parallel.sh
```
- Fetches all 4,282 pages in parallel (20 concurrent jobs)
- Creates `nomes_completo.json` with all 128,000+ names
- Takes ~3-4 minutes to complete
- Requires: curl, jq

**Sequential Shell Script:**
```bash
./fetch_names.sh
```
- Fetches pages sequentially (slower)
- Use only if parallel version has issues

**Python Script:**
```bash
uv run fetch_names.py
```
- Alternative Python implementation using requests library
- May have network issues in sandboxed environments

### Surnames (Sobrenomes)

**API Endpoint:** `https://servicodados.ibge.gov.br/api/v3/nomes/2022/localidade/0/ranking/sobrenome`

**Parallel Shell Script (Recommended):**
```bash
./fetch_sobrenomes_parallel.sh
```
- Fetches all 6,721 pages in parallel (20 concurrent jobs)
- Creates `sobrenomes_completo.json` with all 201,000+ surnames
- Takes ~4-5 minutes to complete
- Requires: curl, jq

**Sequential Shell Script:**
```bash
./fetch_sobrenomes.sh
```
- Fetches pages sequentially (slower)
- Use only if parallel version has issues

**Python Script:**
```bash
uv run fetch_sobrenomes.py
```
- Alternative Python implementation using requests library
- May have network issues in sandboxed environments

## Output Files

- `sample.json` - Example paginated response for names (page 2 of 4,282)
- `nomes_completo.json` - Complete dataset with all Brazilian first names (~128,000 names, 7.9MB)
- `sobrenomes_completo.json` - Complete dataset with all Brazilian surnames (~201,000 surnames, 12MB)

## Development Status

Python 3.11 project initialized with uv. Data fetching scripts are functional and tested.
