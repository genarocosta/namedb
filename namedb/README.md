# namedb - Brazilian Name Generator

A Python library for generating realistic Brazilian full names based on IBGE (Instituto Brasileiro de Geografia e Estatística) frequency data.

## Features

- Generates authentic Brazilian full names using real frequency data from IBGE
- Names are selected using weighted probability based on actual occurrence frequencies
- Each full name consists of:
  - 1 first name (from 128,428+ Brazilian first names)
  - 2-5 surnames (from 201,571+ Brazilian surnames)
- Simple, intuitive API

## Installation

The library is included in this repository. Simply ensure you have the required data files:
- `nomes_completo.json` (Brazilian first names with frequency data)
- `sobrenomes_completo.json` (Brazilian surnames with frequency data)

## Usage

### Basic Usage

```python
import namedb

# Generate 10 random Brazilian full names
names = namedb.generate_names(10)
for name in names:
    print(name)
```

### Using the NameGenerator Class

```python
from namedb import NameGenerator

# Create a generator instance
generator = NameGenerator()

# Generate a single name
name = generator.generate_full_name()
print(name)

# Generate multiple names
names = generator.generate_names(5)
for name in names:
    print(name)

# Check statistics
print(f"Total first names: {len(generator.nomes):,}")
print(f"Total surnames: {len(generator.sobrenomes):,}")
```

### Custom Data Paths

```python
import namedb

# Use custom paths for data files
names = namedb.generate_names(
    quantity=10,
    nomes_path="/path/to/nomes_completo.json",
    sobrenomes_path="/path/to/sobrenomes_completo.json"
)
```

## Example Output

```
maria silva santos oliveira
jose almeida souza
ana rodrigues ferreira costa silva
joao pereira lima
gabriel santos costa alves souza
```

## How It Works

1. **Data Loading**: The library loads Brazilian first names and surnames from IBGE JSON data files
2. **Frequency-Based Selection**: Each name and surname is selected using weighted random selection based on their `frequencia` (frequency) field
3. **Name Composition**: A full name is composed of:
   - One first name (weighted by frequency)
   - 2-5 surnames (each weighted by frequency)

The probability of selecting a name is proportional to its frequency in the Brazilian population, ensuring realistic name generation.

## Data Source

The data comes from IBGE's official API:
- First names: `https://servicodados.ibge.gov.br/api/v3/nomes/2022/localidade/0/ranking/nome`
- Surnames: `https://servicodados.ibge.gov.br/api/v3/nomes/2022/localidade/0/ranking/sobrenome`

## API Reference

### `generate_names(quantity, nomes_path=None, sobrenomes_path=None)`

Convenience function to generate Brazilian full names.

**Parameters:**
- `quantity` (int): Number of names to generate
- `nomes_path` (str, optional): Path to nomes_completo.json
- `sobrenomes_path` (str, optional): Path to sobrenomes_completo.json

**Returns:**
- `List[str]`: List of full Brazilian names

### `NameGenerator(nomes_path=None, sobrenomes_path=None)`

Class for generating Brazilian names with more control.

**Methods:**
- `generate_full_name()`: Generate a single full name
- `generate_names(quantity)`: Generate multiple full names

**Attributes:**
- `nomes`: List of all first names
- `nomes_weights`: List of frequencies for first names
- `sobrenomes`: List of all surnames
- `sobrenomes_weights`: List of frequencies for surnames

## License

This library uses public data from IBGE (Brazilian Institute of Geography and Statistics).
