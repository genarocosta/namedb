"""
Example usage of the namedb library.
"""
import namedb


def main():
    print("=" * 60)
    print("Brazilian Name Generator - Example Usage")
    print("=" * 60)
    print()

    # Generate 10 names using the convenience function
    print("Generating 10 Brazilian full names:")
    print("-" * 60)
    names = namedb.generate_names(10)
    for i, name in enumerate(names, 1):
        print(f"{i:2d}. {name}")
    print()

    # Using the NameGenerator class for more control
    print("Generating 5 more names using NameGenerator class:")
    print("-" * 60)
    generator = namedb.NameGenerator()
    for i in range(5):
        print(f"{i+1:2d}. {generator.generate_full_name()}")
    print()

    # Statistics
    print("Library Statistics:")
    print("-" * 60)
    print(f"Total first names loaded: {len(generator.nomes):,}")
    print(f"Total surnames loaded: {len(generator.sobrenomes):,}")
    print()


if __name__ == "__main__":
    main()
