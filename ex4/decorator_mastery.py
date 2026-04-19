from functools import wraps
import time
from typing import Callable, TypeVar, Any, cast


T = TypeVar("T")


def spell_timer(func: Callable[..., T]) -> Callable[..., T]:

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> T:
        print(f"Casting {func.__name__}...")
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"Spell completed in {elapsed:.3f} seconds")
        return result

    return wrapper


def power_validator(min_power: int) -> Callable[[Callable[..., str]], Callable[..., str]]:

    def decorator(func: Callable[..., str]) -> Callable[..., str]:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> str:
            power: int | None = None

            if "power" in kwargs and isinstance(kwargs["power"], int):
                power = cast(int, kwargs["power"])
            else:
                if len(args) >= 1 and isinstance(args[0], int):
                    power = cast(int, args[0])
                else:
                    for value in reversed(args[1:]):
                        if isinstance(value, int):
                            power = cast(int, value)
                            break

            if power is None or power < min_power:
                return "Insufficient power for this spell"
            return func(*args, **kwargs)

        return wrapper

    return decorator


def retry_spell(max_attempts: int) -> Callable[[Callable[..., str]], Callable[..., str]]:

    def decorator(func: Callable[..., str]) -> Callable[..., str]:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> str:
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt < max_attempts:
                        print(f"Spell failed, retrying... (attempt {attempt}/{max_attempts})")
                        continue
                    return f"Spell casting failed after {max_attempts} attempts"

            return f"Spell casting failed after {max_attempts} attempts"  # defensive

        return wrapper

    return decorator


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        stripped = name.strip()
        if len(stripped) < 3:
            return False
        return all(ch.isalpha() or ch.isspace() for ch in stripped)

    @power_validator(min_power=10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


@spell_timer
def fireball() -> str:
    time.sleep(0.101)
    return "Fireball cast!"


@retry_spell(max_attempts=3)
def flaky_spell() -> str:
    #always fails bash tban
    raise RuntimeError("boom")


if __name__ == "__main__":
    print("Testing spell timer...")
    result = fireball()
    print("Result:", result)

    print("\nTesting retrying spell...")
    print(flaky_spell())
    print("Waaaaaaagh spelled !")

    print("\nTesting MageGuild...")
    print(MageGuild.validate_mage_name("Gandalf"))
    print(MageGuild.validate_mage_name("x!"))
    guild = MageGuild()
    print(guild.cast_spell("Lightning", 15))
    print(guild.cast_spell("Lightning", 5))
