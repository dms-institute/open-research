"""HUM-1a. Static payload-only moment about a horizontal joint axis."""


def moment_nm(mass_kg, horizontal_offset_m):
    if mass_kg < 0 or horizontal_offset_m < 0:
        raise ValueError("Expected nonnegative mass and offset magnitude")
    return mass_kg * 9.80665 * horizontal_offset_m


if __name__ == "__main__":
    for label, kg, offset in (("close", 21, 0.15), ("extended", 10, 0.60)):
        print(f"{label} example, {kg} kg at {offset} m gives "
              f"{moment_nm(kg, offset):.2f} N m per arm")
