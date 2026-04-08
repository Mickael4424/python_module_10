from collections.abc import Callable


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combined_spell(target: str, power: int) -> tuple[str, str]:
        result1 = spell1(target, power)
        result2 = spell2(target, power)
        return (result1, result2)
    return combined_spell


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amplified_spell(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)
    return amplified_spell


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def conditional_spell(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"
    return conditional_spell


def spell_sequence(spells: list[Callable]) -> Callable:
    def sequence_executor(target: str, power: int) -> list[str]:
        return [s(target, power) for s in spells]
    return sequence_executor


def main():

    def fireball(target: str, power: int) -> str:
        return f"Fireball hits {target} for {power} damage"

    def heal(target: str, power: int) -> str:
        return f"Heal restores {target} for {power} HP"

    # combined spell
    print("\nTesting spell combiner...")
    combined = spell_combiner(fireball, heal)
    print(f"Combined spell result: {combined('Dragon', 5)}")

    # power amplified
    print("\nTesting power amplifier...")
    mega_fireball = power_amplifier(fireball, 3)
    print(f"Power amplified: {mega_fireball('Goblin', 10)}")

    # conditional caster
    print("\nTesting conditional caster...")

    def is_strong_enough(target: str, power: int) -> bool:
        return power > 20

    safe_spell = conditional_caster(is_strong_enough, fireball)
    print(f"Power 25: {safe_spell('Orc', 25)}")
    print(f"Power 15: {safe_spell('Orc', 15)}")

    # spell sequence
    print("\nTesting spell sequence...")
    sequence = spell_sequence([fireball, heal, fireball])
    print(f"Sequence results: {sequence('Golem', 40)}")


if __name__ == "__main__":
    main()
