"""Pixel art of the pet as SVG shapes."""

from .species import EGG, LANGUAGE_BODY, SPECIES


PIXEL = 10
INK = "#161b22"

# the same animal gets bigger as it grows
SCALES = {"egg": 1.0, "baby": 0.55, "kid": 0.7, "teen": 0.85, "adult": 1.0}

# these moods wash out the species color
MOOD_COLORS = {"sick": "#b7bd8f", "fainted": "#8b949e"}


def cell(x, y, color, w=1, h=1):
    return (f'<rect x="{x * PIXEL}" y="{y * PIXEL}" width="{w * PIXEL}" '
            f'height="{h * PIXEL}" fill="{color}"/>')


def face(mood, eyes, mouth):
    parts = []
    for x in (3, 9):
        y = eyes
        if mood == "fainted":
            parts.append(cell(x, y + 0.5, INK, 2, 0.5))
        elif mood == "happy":
            parts += [cell(x, y + 0.5, INK, 0.5, 0.5), cell(x + 0.5, y, INK),
                      cell(x + 1.5, y + 0.5, INK, 0.5, 0.5)]
        elif mood == "sick":
            parts += [cell(x, y, INK, 0.5, 0.5), cell(x + 1.5, y, INK, 0.5, 0.5),
                      cell(x + 0.5, y + 0.5, INK, 1, 0.5),
                      cell(x, y + 1, INK, 0.5, 0.5), cell(x + 1.5, y + 1, INK, 0.5, 0.5)]
        else:
            parts += [cell(x + 0.5, y, INK, 1, 1.5), cell(x + 0.5, y, "#fff", 0.5, 0.5)]
    if mouth is None:
        pass
    elif mood == "happy":
        parts += [cell(6, mouth, INK, 2, 1), cell(6.5, mouth + 0.5, "#ff7b72", 1, 0.5)]
    elif mood == "normal":
        parts.append(cell(6, mouth, INK, 2, 0.5))
    else:
        parts += [cell(6, mouth, INK, 2, 0.5), cell(5.5, mouth + 0.5, INK, 0.5, 0.5),
                  cell(8, mouth + 0.5, INK, 0.5, 0.5)]
    return "".join(parts)


def pixels(rows, colors):
    return "".join(
        cell(x, y, colors[char])
        for y, row in enumerate(rows)
        for x, char in enumerate(row)
        if char != "."
    )


def sprite(species, stage, mood, language=None):
    info = SPECIES[species]
    body = LANGUAGE_BODY.get((language or "").casefold(), info["body"])
    colors = {"#": INK, "x": INK, "w": "#fff8e7", "r": "#f85149",
              "o": MOOD_COLORS.get(mood, body),
              "a": MOOD_COLORS.get(mood, info["accent"])}
    if stage == "egg":
        return pixels(EGG, colors)
    art = pixels(info["rows"], colors) + face(mood, info["eyes"], info["mouth"])
    scale = SCALES[stage]
    # scale around the bottom center so the pet stays on the ground
    return (f'<g transform="translate({7 * PIXEL * (1 - scale):g} '
            f'{12 * PIXEL * (1 - scale):g}) scale({scale})">{art}</g>')
