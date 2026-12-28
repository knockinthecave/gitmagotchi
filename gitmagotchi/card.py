"""The profile card around the pet."""

from html import escape

from .species import SPECIES
from .sprite import sprite


def gauge(y, label, value, text, color):
    width = round(190 * max(0.0, min(1.0, value)))
    return (
        f'<text x="200" y="{y + 9}" class="label">{label}</text>'
        f'<rect x="250" y="{y}" width="190" height="10" rx="5" fill="#30363d"/>'
        f'<rect x="250" y="{y}" width="{width}" height="10" rx="5" fill="{color}"/>'
        f'<text x="450" y="{y + 9}" class="value">{text}</text>'
    )


def render(pet):
    xp_text = f"{pet.xp}/{pet.next_xp}" if pet.next_xp else f"{pet.xp}"
    motion = "" if pet.mood == "fainted" else 'class="pet"'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="520" height="190" viewBox="0 0 520 190" role="img" aria-label="{escape(pet.login)}의 깃마고치: {pet.stage_label}, {escape(pet.message)}">
<style>
  text {{ font-family: -apple-system, 'Segoe UI', 'Apple SD Gothic Neo', sans-serif; fill: #e6edf3; }}
  .title {{ font-size: 15px; font-weight: 700; }}
  .label, .value {{ font-size: 11px; fill: #8b949e; }}
  .message {{ font-size: 13px; }}
  .pet {{ animation: bob 1.2s steps(2, end) infinite; }}
  @keyframes bob {{ 50% {{ transform: translateY(-6px); }} }}
  @media (prefers-reduced-motion: reduce) {{ .pet {{ animation: none; }} }}
</style>
<rect width="519" height="189" x="0.5" y="0.5" rx="12" fill="#0d1117" stroke="#30363d"/>
<rect x="14" y="16" width="164" height="158" rx="10" fill="#c7d9b7"/>
<ellipse cx="96" cy="160" rx="60" ry="7" fill="#a9bd9a"/>
<g transform="translate(26 40)" shape-rendering="crispEdges"><g {motion}>{sprite(pet.species, pet.stage, pet.mood, pet.language)}</g></g>
<text x="200" y="34" class="title">{escape(pet.login)}의 깃마고치 · {pet.stage_label} {SPECIES[pet.species]["label"]}</text>
<text x="200" y="56" class="message">{escape(pet.message)}</text>
{gauge(76, "XP", pet.progress, xp_text, "#a371f7")}
{gauge(98, "포만감", pet.fullness / 100, f"{pet.fullness}%", "#ffa657")}
{gauge(120, "행복", pet.happiness / 100, f"{pet.happiness}%", "#ff7b72")}
<text x="200" y="164" class="label">{escape(pet.language or "언어 없음")} · 태어난 지 {pet.age}일 · 연속 {pet.streak}일 활동</text>
</svg>
"""
