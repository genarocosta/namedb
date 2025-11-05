"""
Brazilian name generator using IBGE frequency data.
"""
import json
import random
from pathlib import Path
from typing import List, Dict, Tuple


class NameGenerator:
    """Generates Brazilian full names based on frequency probabilities."""

    def __init__(self, nomes_path: str = None, sobrenomes_path: str = None):
        """
        Initialize the name generator with data files.

        Args:
            nomes_path: Path to nomes_completo.json (defaults to repo root)
            sobrenomes_path: Path to sobrenomes_completo.json (defaults to repo root)
        """
        if nomes_path is None:
            nomes_path = Path(__file__).parent.parent / "nomes_completo.json"
        if sobrenomes_path is None:
            sobrenomes_path = Path(__file__).parent.parent / "sobrenomes_completo.json"

        self.nomes_path = Path(nomes_path)
        self.sobrenomes_path = Path(sobrenomes_path)

        self.nomes: List[str] = []
        self.nomes_weights: List[float] = []
        self.sobrenomes: List[str] = []
        self.sobrenomes_weights: List[float] = []

        self._load_data()

    def _load_data(self):
        """Load and process name and surname data from JSON files."""
        # Load first names
        with open(self.nomes_path, 'r', encoding='utf-8') as f:
            nomes_data = json.load(f)

        # Extract names and frequencies
        # Handle both array format and paginated format
        items = nomes_data if isinstance(nomes_data, list) else nomes_data.get('items', [])
        for item in items:
            self.nomes.append(item['nome'])
            self.nomes_weights.append(item['frequencia'])

        # Load surnames
        with open(self.sobrenomes_path, 'r', encoding='utf-8') as f:
            sobrenomes_data = json.load(f)

        # Extract surnames and frequencies
        # Handle both array format and paginated format
        items = sobrenomes_data if isinstance(sobrenomes_data, list) else sobrenomes_data.get('items', [])
        for item in items:
            self.sobrenomes.append(item['nome'])
            self.sobrenomes_weights.append(item['frequencia'])

    def _select_weighted(self, items: List[str], weights: List[float]) -> str:
        """
        Select an item based on weighted probabilities.

        Args:
            items: List of items to choose from
            weights: List of weights (frequencies) for each item

        Returns:
            A randomly selected item based on weights
        """
        return random.choices(items, weights=weights, k=1)[0]

    def generate_full_name(self) -> str:
        """
        Generate a single full name with 1 first name and 2-5 surnames.

        Returns:
            A full Brazilian name as a string
        """
        # Select one first name
        first_name = self._select_weighted(self.nomes, self.nomes_weights)

        # Select 2-5 surnames
        num_surnames = random.randint(2, 5)
        surnames = [
            self._select_weighted(self.sobrenomes, self.sobrenomes_weights)
            for _ in range(num_surnames)
        ]

        # Combine into full name
        full_name = f"{first_name} {' '.join(surnames)}"
        return full_name

    def generate_names(self, quantity: int) -> List[str]:
        """
        Generate multiple full names.

        Args:
            quantity: Number of names to generate

        Returns:
            List of full Brazilian names
        """
        return [self.generate_full_name() for _ in range(quantity)]


def generate_names(quantity: int, nomes_path: str = None, sobrenomes_path: str = None) -> List[str]:
    """
    Convenience function to generate Brazilian full names.

    Args:
        quantity: Number of names to generate
        nomes_path: Optional path to nomes_completo.json
        sobrenomes_path: Optional path to sobrenomes_completo.json

    Returns:
        List of full Brazilian names

    Example:
        >>> import namedb
        >>> names = namedb.generate_names(10)
        >>> for name in names:
        ...     print(name)
    """
    generator = NameGenerator(nomes_path, sobrenomes_path)
    return generator.generate_names(quantity)
