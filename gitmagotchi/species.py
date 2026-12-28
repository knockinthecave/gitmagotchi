"""Which language dresses the hamster how. Every pet is the same hamster."""


# Pixel art: '#' outline, 'o' fur, 'w' belly, 'p' pink, '1'/'2' hat colors
HAMSTER = [
    "..............",
    ".##........##.",
    "#pp########pp#",
    "#poooooooooop#",
    ".#oooooooooo#.",
    "#oooooooooooo#",
    "#ppoowwwwoopp#",
    "#oowwwwwwwwoo#",
    "#owwwwwwwwwwo#",
    ".#wwwwwwwwww#.",
    "..#wwwwwwww#..",
    "..###....###..",
]

# eyes: top row of the eyes. mouth: mouth row
EYES, MOUTH = 4, 7

# the fur color and the hat on the head tell the language apart
SPECIES = {
    "ribbon": {
        "label": "리본 햄스터", "languages": ("JavaScript", "TypeScript", "Vue", "Svelte"),
        "body": "#f2cc60", "hat_colors": ("#ff6b9d", "#ff6b9d"),
        "hat": ("##..##", "#1##1#", "##..##"),
    },
    "sprout": {
        "label": "새싹 햄스터", "languages": ("Python", "Jupyter Notebook"),
        "body": "#7ab6e8", "hat_colors": ("#6fcf5b", "#6fcf5b"),
        "hat": ("11..11", ".1111.", "..##.."),
    },
    "crown": {
        "label": "왕관 햄스터", "languages": ("Kotlin",),
        "body": "#b18cff", "hat_colors": ("#ffd43b", "#ff6b6b"),
        "hat": ("1.11.1", "111111", "#1221#"),
    },
    "propeller": {
        "label": "프로펠러 햄스터", "languages": ("Go", "HCL"),
        "body": "#7fd5ea", "hat_colors": ("#ff7b72", "#ffd43b"),
        "hat": ("11##22", "..##..", ".1221."),
    },
    "gear": {
        "label": "톱니 햄스터", "languages": ("Rust",),
        "body": "#ff9a76", "hat_colors": ("#9aa4ae", "#9aa4ae"),
        "hat": (".1111.", "11##11", ".1111."),
    },
    "helmet": {
        "label": "안전모 햄스터", "languages": ("C", "C++", "C#", "Assembly"),
        "body": "#a8dd8f", "hat_colors": ("#ffd43b", "#f0a020"),
        "hat": ("..22..", ".1111.", "222222"),
    },
    "feather": {
        "label": "깃털 햄스터", "languages": ("Swift", "Dart", "Objective-C"),
        "body": "#ff9d73", "hat_colors": ("#79c0ff", "#79c0ff"),
        "hat": ("...11.", "..11..", ".##..."),
    },
    "headphones": {
        "label": "헤드폰 햄스터", "languages": ("Shell", "PowerShell", "Makefile", "Nix"),
        "body": "#aab4cc", "hat_colors": ("#ff7b72", "#ff7b72"),
        "hat": (".####.", "#....#", "1....1"),
    },
    "coffee": {
        "label": "커피 햄스터", "languages": ("Java", "Scala", "Groovy"),
        "body": "#d9b08c", "hat_colors": ("#f0f3f6", "#b07219"),
        "hat": (".2.2..", "#222#.", "#111##"),
    },
    "box": {
        "label": "상자 햄스터", "languages": ("Dockerfile",),
        "body": "#8ecbf5", "hat_colors": ("#c69c6d", "#f3d3a4"),
        "hat": ("######", "#1221#", "#1221#"),
    },
    "party": {
        "label": "고깔 햄스터", "languages": ("PHP",),
        "body": "#c3c9f0", "hat_colors": ("#ff9bce", "#ffd43b"),
        "hat": ("..22..", "..11..", ".1221."),
    },
    "basic": {
        "label": "꼬마 햄스터", "languages": (),
        "body": "#e8b978", "hat_colors": ("#e8b978", "#e8b978"),
        "hat": (),
    },
}

EGG = [
    ".....####.....",
    "....#wwww#....",
    "...#wwoowwx...",
    "..#wwwoowwwx..",
    "..#wwwwwwwwx..",
    ".#woowwwwwww#.",
    ".#woowwwwoww#.",
    ".#wwwwwwooow#.",
    ".#wwwwwwwoww#.",
    "..#wwwwwwwww..",
    "...##wwwww##..",
    ".....#####....",
]

# languages that share an animal but have their own color
LANGUAGE_BODY = {
    "typescript": "#5b9be6", "vue": "#63d3a1", "svelte": "#ff7a45",
    "swift": "#ff8a5c", "dart": "#4fd0e0", "kotlin": "#b18cff", "c#": "#b48ead",
}
