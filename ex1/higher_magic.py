from typing import Callable

Spell = Callable[[str, int], str]
Condition = Callable[[str, int], bool]

def spell_combiner(spell1: Spell, spell2: Spell) -> Callable[[str, int], tuple[str, str]]:
    def combined(target: str, power: int) -> tuple[str, str]:
        return spell1(target, power), spell2(target, power)

    return combined


def power_amplifier(base_spell: Spell, multiplier: int) -> Spell:
    def amplified(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)

    return amplified


def conditional_caster(condition: Condition, spell: Spell) -> Spell:
    def maybe_cast(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"

    return maybe_cast


def spell_sequence(spells: list[Spell]) -> Callable[[str, int], list[str]]:
    def cast_all(target: str, power: int) -> list[str]:
        return [s(target, power) for s in spells]

    return cast_all
##################################################################################
def fireball(target: str, power: int) -> str:
    return f"Fireball hits {target} for {power} damage"

def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"

def shield(target: str, power: int) -> str:
    return f"Shield protects {target} absorbing {power} damage"

def strong_enough(target: str, power: int) -> bool:
    return power >= 5

if __name__ == "__main__":
    target = "Dragon"
    power = 10

    print("Testing spell combiner...")
    combined = spell_combiner(fireball, heal)
    result1, result2 = combined(target, power)
    print("Combined spell result:", result1 + ";", result2)

    print("\nTesting power amplifier...")
    mega_fireball = power_amplifier(fireball, 3)
    print("Original:", power, ", Amplified:", power * 3)
    print("Mega spell result:", mega_fireball(target, power))

    print("\nTesting conditional caster...")
    safe_fireball = conditional_caster(strong_enough, fireball)
    print("Power 3 =>", safe_fireball(target, 3))
    print("Power 10 =>", safe_fireball(target, 10))

    print("\nTesting spell sequence...")
    combo = spell_sequence([fireball, shield, heal])
    results = combo(target, 7)
    print("Sequence results:", results)

    print("\nTesting callable()...")
    print("fireball is callable:", callable(fireball))
    print("42 is callable:", callable(42))
