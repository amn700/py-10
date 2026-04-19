def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts, key=lambda x: x['power'], reverse=True)

def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda x : x['power'] >= min_power, mages))

def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda x : "* " + x + " *", spells))

def mage_stats(mages: list[dict]) -> dict:
    max_power = max(mages, key=lambda x : x['power'])['power']
    min_power = min(mages, key=lambda x : x['power'])['power']
    avg_power = round(sum(mage['power'] for mage in mages) / len(mages), 2)
    return {'max_power': max_power, 'min_power': min_power, 'avg_power': avg_power}

if __name__ == "__main__":
    artifacts = [
        {'name': 'Crystal Orb', 'power': 85, 'type': 'orb'},
        {'name': 'Fire Staff', 'power': 92, 'type': 'staff'},
        {'name': 'Healing Potion', 'power': 50, 'type': 'potion'},
    ]

    mages = [
        {'name': 'Gandalf', 'power': 10, 'element': 'fire'},
        {'name': 'Merlin', 'power': 9, 'element': 'water'},
        {'name': 'Saruman', 'power': 8, 'element': 'earth'},
        {'name': 'Radagast', 'power': 6, 'element': 'air'},
        {'name': 'Alatar', 'power': 5, 'element': 'fire'},
        {'name': 'Pallando', 'power': 4, 'element': 'water'},
        {'name': 'Morgana', 'power': 7, 'element': 'earth'},
    ]
    spells = ['fireball', 'heal', 'shield']

    print("Testing artifact sorter...\n")
    sorted_artifacts = artifact_sorter(artifacts)
    print(f"{sorted_artifacts[0]['name']} ({sorted_artifacts[0]['power']} power)", end="")
    print(f" comes before", end=" ")
    print(f"{sorted_artifacts[1]['name']} ({sorted_artifacts[1]['power']} power)")
    
    print("\nTesting spell transformer...\n")
    transformed_spells = spell_transformer(spells)
    print(" ".join(transformed_spells))

    print("\nTesting mage stats...\n")
    stats = mage_stats(mages)
    print("Mages and their stats:")
    for mage in mages:
        print(f"  {mage['name']}: Power = {mage['power']}, Element = {mage['element']}")
    print(f"Max Power: {stats['max_power']}")
    print(f"Min Power: {stats['min_power']}")
    print(f"Average Power: {stats['avg_power']}")

    print("\nTesting power filter...\n")
    filtered_mages = power_filter(mages, 7)
    print(f"Mages with power greater than or equal to 7 are:\n{', '.join(mage['name'] for mage in filtered_mages)}.")