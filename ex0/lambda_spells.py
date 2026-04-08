from typing import Any

Mage = dict[str, Any]
Artifact = dict[str, Any]


def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts, key=lambda p: p["power"], reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda m: m["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda x: "* " + x + " *", spells))


def mage_stats(mages: list[dict]) -> dict:
    max_power = max(mages, key=lambda m: m["power"])["power"]
    min_power = min(mages, key=lambda m: m["power"])["power"]
    avg_power = round(sum(m["power"] for m in mages) / len(mages), 2)
    return {
        "max_power": max_power,
        "min_power": min_power,
        "avg_power": avg_power
    }


def main() -> None:

    artifacts: list[Artifact] = [
        {'name': 'Water Chalice', 'power': 72, 'type': 'weapon'},
        {'name': 'Earth Shield', 'power': 75, 'type': 'accessory'},
        {'name': 'Wind Cloak', 'power': 115, 'type': 'relic'},
        {'name': 'Light Prism', 'power': 68, 'type': 'focus'}
    ]

    mages: list[Mage] = [
        {'name': 'River', 'power': 52, 'element': 'earth'},
        {'name': 'Sage', 'power': 87, 'element': 'lightning'},
        {'name': 'Luna', 'power': 88, 'element': 'wind'},
        {'name': 'Jordan', 'power': 79, 'element': 'wind'},
        {'name': 'Jordan', 'power': 71, 'element': 'ice'}
    ]

    spells: list[str] = ['heal', 'fireball', 'flash', 'earthquake']

    print("\nTesting artifacts sorter...")
    result: list[dict] = (artifact_sorter(artifacts))
    print(result)
    print(f"{result[0]['name']} ({result[0]['power']} power)"
          f" comes before {result[1]['name']} ({result[1]['power']} power)")

    print("\nTesting power filter...")
    print(power_filter(mages, 50))

    print("\nTesting spell transformer...")
    print(spell_transformer(spells))

    print("\nTesting mage_stats..")
    print(mage_stats(mages))


if __name__ == "__main__":
    main()
