import tkinter as tk
from tkinter import ttk, messagebox
import random
import math

# ── Dutch Fictional Names ──────────────────────────────────────────────────────

FIRST_NAMES = [
    "Bram","Sander","Joost","Daan","Lars","Finn","Ruben","Thijs",
    "Kees","Dirk","Henk","Erik","Wouter","Maarten","Niels","Tim",
    "Bas","Joren","Stijn","Floris","Luuk","Arno","Bert","Gijs",
    "Hugo","Ivo","Jelle","Koen","Levi","Mart","Olaf","Pieter",
    "Quinten","Stefan","Tijs","Victor","Willem","Xander","Yannick",
    "Arne","Boris","Cas","Diederik","Ernst","Frank","Gerben",
    "Harm","Ico","Jasper","Klaas","Lieuwe","Michiel","Nathan",
    "Pim","Roel","Sven","Tobias","Vince","Wim","Axel","Brent",
    "Coen","Davy","Emile","Ferry","Geert","Hans","Jeroen","Kevin",
    "Leon","Marc","Nout","Otto","Paul","Reinier","Siem","Theo",
    "Valentijn","Werner","Adriaan","Bjorn","Christiaan","Dennis",
    "Ewoud","Freek","Guido","Harmen","Jaap","Kobe","Laurens",
    "Menno","Rik","Timo","Wijnand","Joep","Robbert","Teun",
    "Wessel","Zweder","Piebe","Ynze","Barent","Hielke","Obe",
]

LAST_NAMES = [
    "van den Berg","de Vries","Jansen","Bakker","de Boer","Visser",
    "Smit","Meijer","Mulder","de Groot","Bos","Peters","Hendriks",
    "van Leeuwen","Willems","de Wit","Dijkstra","Peeters",
    "van den Broek","Claassen","Vermeulen","Kuiper","Lammers",
    "Hoekstra","van Beek","Postma","Brouwer","de Jong","van Vliet",
    "Blom","de Bruijn","Groen","Huisman","Prins","Bosman",
    "Schouten","Hermans","Snel","Timmer","van Os","Wolters",
    "Arts","Beekman","Cramer","Elbers","Faber","Geurs","Hermsen",
    "Joosten","Klaver","Laan","Mostert","Nooijen","Rijken",
    "Schreurs","Theunissen","Veen","Westerhof","Zijlstra","Aalbers",
    "Berendsen","Coenen","Damen","Evers","Fransen","Gijsen",
    "Hoeven","Idema","Jager","Linders","Moonen","Pols","Simons",
    "Timmermans","Vergouwen","Wegman","van der Laan","Otten",
    "Rietveld","Verhoeven","Martens","Boers","van Dam","van Zanten",
    "van der Meer","Hendriksen","van der Heijden","Koopmans",
    "Nijhuis","van Tilburg","Donkers","Geerts","van Rijn","Stam",
    "van der Steen","Ouwehand","Zondag","Jacobs","Rakers",
    "Veldhuis","Overbeek","Terpstra","Ridderbos","Dorrestein",
]

# ── Staff Name Pools (separate from rider names) ───────────────────────────────

STAFF_FIRST_NAMES_MALE = [
    "Albert","Bernard","Christoph","David","Eduard","Florian","Gerard",
    "Heinrich","Igor","Jan","Karel","Leopold","Martin","Norbert","Oscar",
    "Patrick","Quentin","Robert","Samuel","Thomas","Ulrich","Vincent",
    "Walter","Xavier","Yves","Zacharias","André","Bart","Cedric","Derek",
    "Emiel","Felix","Gunter","Hein","Isak","Jordi","Kurt","Ludo",
    "Marcel","Nico","Olivier","Pascal","Remco","Siegfried","Timo",
    "Ugo","Vic","Wouter","Xander","Yannick","Zeno","Alain","Bruno",
    "Claude","Dirk","Etienne","François","Gaston","Herman","Ivan",
    "Jules","Klaus","Louis","Maurice","Noël","Octave","Pierre",
]

STAFF_FIRST_NAMES_FEMALE = [
    "Anna","Bianca","Clara","Diana","Elena","Femke","Griet","Hanna",
    "Iris","Julia","Karen","Laura","Maaike","Nora","Olga","Petra",
    "Quinn","Rosa","Sara","Tine","Ursula","Vera","Wendy","Xenia",
    "Yvonne","Zoë","Anke","Britt","Céline","Dorien","Els","Fien",
    "Greetje","Helga","Inge","Joke","Katrien","Lies","Mia","Nathalie",
    "Olivia","Pauline","Ria","Sofie","Trees","Uma","Veerle","Willeke",
    "Axelle","Bénédicte","Christine","Dominique","Elke","Florence",
    "Goele","Hannelore","Ilse","Josée","Kristien","Lien","Marlies",
    "Nancy","Orphée","Pascale","Régine","Silvie","Tinne","Valérie",
]

STAFF_LAST_NAMES = [
    "Aerts","Bogaert","Claeys","Declercq","Eeckhout","Fonteneau",
    "Goossens","Heylen","Impens","Janssen","Knapen","Leclercq",
    "Maes","Nijs","Oosterlinck","Peeraer","Quanten","Raes",
    "Smet","Thijs","Uyttendaele","Vande Velde","Willekens","Xhonneux",
    "Yserbyt","Zanders","Aelbrecht","Brouwers","Cools","Dockx",
    "Evers","Frijns","Gielen","Houben","Ivens","Jacobs","Konings",
    "Lemmens","Michiels","Noben","Opdebeeck","Papen","Ramakers",
    "Stevens","Timmermans","Ulens","Voeten","Wijnants","Xhenseval",
    "Ysebaert","Zegers","Adriaensen","Bogaers","Crompvoets","Dries",
    "Engelen","Frederix","Geurts","Hermans","Ingels","Jorissen",
    "Kennis","Luyten","Mertens","Naets","Otten","Philippen",
]

# ── Appearance ────────────────────────────────────────────────────────────────

SKIN_TONES   = ["#FFE0CA","#F5CBA7","#E0AC69","#C68642","#8B6350","#6B3A2A"]
HAIR_COLORS  = ["#1a1208","#3B2314","#7a5c28","#C8A060","#d4b896","#F0F0E8"]
EYE_COLORS   = ["#4A90D4","#7B5E3C","#4A8C59","#708090","#5C4033","#3A6E4A"]
HAIR_STYLES  = ["short","short","medium","long","bald","curly"]
BEARD_STYLES = ["none","none","none","stubble","full","goatee"]

FEMALE_HAIR_STYLES = ["medium","long","long","curly","short","long"]
FEMALE_BEARD_STYLES = ["none","none","none","none","none","none"]

def generate_appearance(gender="male", age=35):
    hair_styles = FEMALE_HAIR_STYLES if gender == "female" else HAIR_STYLES
    beard_styles = FEMALE_BEARD_STYLES if gender == "female" else BEARD_STYLES

    grey_chance = max(0.0, (age - 35) / 30.0)
    hair_options = HAIR_COLORS.copy()
    if random.random() < grey_chance:
        hair_options = ["#c8c8c8", "#a0a0a0", "#e0e0e0"]

    return {
        "skin":        random.choice(SKIN_TONES),
        "hair_color":  random.choice(hair_options),
        "eye_color":   random.choice(EYE_COLORS),
        "hair_style":  random.choice(hair_styles),
        "beard":       random.choice(beard_styles),
        "thick_brows": random.choice([True, False]),
        "gender":      gender,
        "age":         age,
    }

# ── Skills ────────────────────────────────────────────────────────────────────

SKILL_NAMES     = ["Climbing","Sprinting","Time Trial","Endurance",
                   "Tactics","Recovery","Descending","Team Spirit"]
SKILL_COL_LEFT  = SKILL_NAMES[:4]
SKILL_COL_RIGHT = SKILL_NAMES[4:]
SKILL_CEILING   = 200
WHEELS_DIVISOR  = 10

ARCHETYPES = {
    "climber":      {"Climbing":(38,62),"Sprinting":(5,20),"Time Trial":(18,38),
                     "Endurance":(28,50),"Tactics":(22,44),"Recovery":(22,42),
                     "Descending":(18,40),"Team Spirit":(8,50)},
    "sprinter":     {"Climbing":(4,18),"Sprinting":(38,62),"Time Trial":(12,34),
                     "Endurance":(18,40),"Tactics":(18,42),"Recovery":(18,38),
                     "Descending":(12,32),"Team Spirit":(6,42)},
    "time_trialist":{"Climbing":(14,34),"Sprinting":(10,28),"Time Trial":(38,62),
                     "Endurance":(28,50),"Tactics":(18,40),"Recovery":(22,42),
                     "Descending":(18,38),"Team Spirit":(16,50)},
    "all_rounder":  {"Climbing":(24,48),"Sprinting":(16,36),"Time Trial":(24,48),
                     "Endurance":(26,50),"Tactics":(24,48),"Recovery":(22,42),
                     "Descending":(22,42),"Team Spirit":(14,52)},
    "domestique":   {"Climbing":(14,34),"Sprinting":(8,26),"Time Trial":(12,28),
                     "Endurance":(28,52),"Tactics":(16,36),"Recovery":(26,50),
                     "Descending":(16,32),"Team Spirit":(30,62)},
    "puncheur":     {"Climbing":(26,48),"Sprinting":(24,44),"Time Trial":(16,34),
                     "Endurance":(22,44),"Tactics":(26,48),"Recovery":(18,38),
                     "Descending":(24,44),"Team Spirit":(12,48)},
    "rouleur":      {"Climbing":(12,28),"Sprinting":(14,32),"Time Trial":(26,50),
                     "Endurance":(32,54),"Tactics":(18,40),"Recovery":(26,48),
                     "Descending":(18,36),"Team Spirit":(18,50)},
}

ARCHETYPE_WEIGHTS = {"climber":3,"sprinter":2,"time_trialist":2,
                     "all_rounder":3,"domestique":5,"puncheur":3,"rouleur":2}
SKILL_VALUE_WEIGHTS = {"Climbing":1.30,"Sprinting":1.10,"Time Trial":1.20,
                       "Endurance":1.15,"Tactics":1.00,"Recovery":0.90,
                       "Descending":0.85,"Team Spirit":0.75}

TRANSFER_MIN_MULT = 0.5
TRANSFER_MAX_MULT = 3.0

# ── Race Tactics Options ──────────────────────────────────────────────────────

RACE_TASKS = [
    "Protected Leader",
    "Domestique",
    "Breakaway Hunter",
    "Sprint Specialist",
    "Mountain Support",
]

INTENSITY_LEVELS = [
    "Conservative",
    "Moderate",
    "Aggressive",
    "All-Out",
]

RACE_LINEUP_SIZE = 10
LEADER_TASK = "Protected Leader"

# ── Staff System ──────────────────────────────────────────────────────────────

STAFF_ROLES = {
    "climbing_coach": {
        "title": "Climbing Coach",
        "icon": "⛰",
        "coach_key": "climbing",
        "age_range": (28, 65),
        "base_salary": 2500,
        "salary_per_level": 1500,
        "description": "Improves climbers on mountain stages.",
    },
    "sprint_coach": {
        "title": "Sprint Coach",
        "icon": "⚡",
        "coach_key": "sprint",
        "age_range": (28, 65),
        "base_salary": 2500,
        "salary_per_level": 1500,
        "description": "Develops sprinting power and technique.",
    },
    "tt_coach": {
        "title": "Time Trial Coach",
        "icon": "⏱",
        "coach_key": "time_trial",
        "age_range": (28, 65),
        "base_salary": 2500,
        "salary_per_level": 1500,
        "description": "Specialises in aerodynamics and pacing.",
    },
    "physical_coach": {
        "title": "Physical Coach",
        "icon": "💪",
        "coach_key": "physical",
        "age_range": (26, 60),
        "base_salary": 2800,
        "salary_per_level": 1600,
        "description": "Manages endurance and recovery programmes.",
    },
    "technical_coach": {
        "title": "Technical Coach",
        "icon": "🔧",
        "coach_key": "technical",
        "age_range": (28, 65),
        "base_salary": 2600,
        "salary_per_level": 1400,
        "description": "Handles tactics, descending and team cohesion.",
    },
    "soigneur": {
        "title": "Soigneur",
        "icon": "🤲",
        "coach_key": None,
        "age_range": (24, 60),
        "base_salary": 1800,
        "salary_per_level": 900,
        "description": "Provides massage, nutrition and rider welfare.",
    },
    "logistics_manager": {
        "title": "Logistics Manager",
        "icon": "🚚",
        "coach_key": None,
        "age_range": (26, 60),
        "base_salary": 2000,
        "salary_per_level": 1000,
        "description": "Manages equipment, transport and race logistics.",
    },
    "doctor": {
        "title": "Doctor",
        "icon": "🏥",
        "coach_key": None,
        "age_range": (30, 65),
        "base_salary": 4500,
        "salary_per_level": 2500,
        "description": "Oversees rider health, injuries and medical care.",
    },
}

TRAINER_LEVELS = {
    1: {"name": "Amateur",      "multiplier": 0.50, "capacity": 2},
    2: {"name": "Semi-Pro",     "multiplier": 0.75, "capacity": 3},
    3: {"name": "Professional", "multiplier": 1.00, "capacity": 4},
    4: {"name": "Elite",        "multiplier": 1.25, "capacity": 5},
    5: {"name": "World Class",  "multiplier": 1.50, "capacity": 6},
}

MAX_STAFF_LEVEL = 5

# ── Sponsor System ────────────────────────────────────────────────────────────

SPONSORS = {
    "velotech": {
        "name": "VeloTech Industries",
        "icon": "🔩",
        "weekly_payment": 8000,
        "win_bonus": 5000,        # per race win (1st place)
        "podium_bonus": 2000,     # per podium finish (2nd-3rd)
        "top10_bonus": 500,       # per top-10 finish (4th-10th)
        "description": "A mid-tier bike components manufacturer. Steady income, modest bonuses.",
    },
    "aero_dynamics": {
        "name": "AeroDynamics Pro",
        "icon": "💨",
        "weekly_payment": 5000,
        "win_bonus": 10000,
        "podium_bonus": 4000,
        "top10_bonus": 1000,
        "description": "A performance brand that pays less weekly but rewards race results generously.",
    },
    "dutch_ride": {
        "name": "DutchRide Energy",
        "icon": "⚡",
        "weekly_payment": 12000,
        "win_bonus": 2000,
        "podium_bonus": 800,
        "top10_bonus": 200,
        "description": "An energy drink company offering high weekly pay but small result bonuses.",
    },
}

SPONSOR_SWITCH_COST = 15000  # one-time fee to change sponsor

STARTING_BUDGET = 500_000

# ── Finance Helpers ───────────────────────────────────────────────────────────

def weekly_salary(monthly_salary):
    """Convert a monthly salary to a weekly cost (month ≈ 4.33 weeks)."""
    return round(monthly_salary / 4.33)

TRAINING_BASE_MIN = 1
TRAINING_BASE_MAX = 4

TRAINING_AGE_YOUNG_THRESHOLD = 24
TRAINING_AGE_YOUNG_MULTIPLIER = 1.3
TRAINING_AGE_PRIME_THRESHOLD  = 30
TRAINING_AGE_PRIME_MULTIPLIER = 1.0
TRAINING_AGE_VETERAN_MULTIPLIER = 0.6

NOTABLE_PROGRESS_THRESHOLD = 2

DEFAULT_COACH_LEVELS = {
    "climbing": 1, "sprint": 1, "time_trial": 1,
    "physical": 1, "technical": 1,
}

def get_coach_for_skill(skill):
    from_map = {
        "Climbing": "climbing", "Sprinting": "sprint",
        "Time Trial": "time_trial", "Endurance": "physical",
        "Recovery": "physical", "Tactics": "technical",
        "Descending": "technical", "Team Spirit": "technical",
    }
    return from_map.get(skill)

def get_training_age_multiplier(age):
    if age < TRAINING_AGE_YOUNG_THRESHOLD:  return TRAINING_AGE_YOUNG_MULTIPLIER
    elif age <= TRAINING_AGE_PRIME_THRESHOLD: return TRAINING_AGE_PRIME_MULTIPLIER
    else:                                     return TRAINING_AGE_VETERAN_MULTIPLIER

def generate_staff_member(role_key, level, used_names):
    role = STAFF_ROLES[role_key]
    gender = random.choice(["male", "female"])
    age_lo, age_hi = role["age_range"]
    age = random.randint(age_lo, age_hi)

    first_pool = STAFF_FIRST_NAMES_MALE if gender == "male" else STAFF_FIRST_NAMES_FEMALE
    for _ in range(300):
        first = random.choice(first_pool)
        last  = random.choice(STAFF_LAST_NAMES)
        name  = f"{first} {last}"
        if name not in used_names:
            used_names.add(name)
            break
    else:
        first = random.choice(first_pool) + str(random.randint(10, 99))
        last  = random.choice(STAFF_LAST_NAMES)
        name  = f"{first} {last}"
        used_names.add(name)

    salary = role["base_salary"] + (level - 1) * role["salary_per_level"]
    salary_weekly = weekly_salary(salary)

    return {
        "first_name": first,
        "last_name":  last,
        "gender":     gender,
        "age":        age,
        "level":      level,
        "salary":     salary,
        "salary_weekly": salary_weekly,
        "role_key":   role_key,
        "appearance": generate_appearance(gender, age),
    }

def generate_initial_staff(used_names):
    staff = {}
    for role_key in STAFF_ROLES:
        staff[role_key] = generate_staff_member(role_key, 1, used_names)
    return staff

# ── Age Curves ────────────────────────────────────────────────────────────────

def age_skill_modifier(age):
    peak = 28
    if age < peak: return 0.76 + 0.24*((age-18)/(peak-18))
    return 1.0 - 0.30*((age-peak)/(38-peak))

def age_potential_modifier(age):
    if age <= 23:   return 1.20
    elif age <= 27: return 1.10
    elif age <= 31: return 1.00
    elif age <= 35: return 0.85
    else:           return 0.70

# ── Rider Generation ──────────────────────────────────────────────────────────

def generate_rider_name(used):
    for _ in range(500):
        f, l = random.choice(FIRST_NAMES), random.choice(LAST_NAMES)
        if f"{f} {l}" not in used:
            used.add(f"{f} {l}"); return f, l
    f = random.choice(FIRST_NAMES)+str(random.randint(10,99))
    l = random.choice(LAST_NAMES); used.add(f"{f} {l}"); return f, l

def pick_archetype():
    p = []
    for a, w in ARCHETYPE_WEIGHTS.items(): p.extend([a]*w)
    return random.choice(p)

def generate_skills(archetype, age):
    mod = age_skill_modifier(age)
    return {s: max(1, min(SKILL_CEILING,
            int(random.randint(*ARCHETYPES[archetype][s])*mod)))
            for s in SKILL_NAMES}

def calculate_overall(skills):
    tw = sum(SKILL_VALUE_WEIGHTS.values())
    return round(sum(skills[s]*SKILL_VALUE_WEIGHTS[s] for s in SKILL_NAMES)/tw, 1)

def calculate_value(skills, age):
    ovr  = calculate_overall(skills)
    base = (ovr**2.5)*110*age_potential_modifier(age)
    if ovr >= 52:   base *= 1.40
    elif ovr >= 44: base *= 1.15
    return max(10_000, int(round(base/100)*100))

def generate_team(n=20):
    riders, used = [], set()
    aw = [2,3,4,5,6,7,8,8,8,7,7,6,5,4,3,2,2,1,1,1,1]
    for _ in range(n):
        first, last = generate_rider_name(used)
        age    = random.choices(range(18,39), weights=aw, k=1)[0]
        arch   = pick_archetype()
        skills = generate_skills(arch, age)
        riders.append({
            "first_name":first, "last_name":last, "age":age,
            "archetype":arch.replace("_"," ").title(),
            "skills":skills, "overall":calculate_overall(skills),
            "value":calculate_value(skills,age),
            "on_market":False, "asking_price":0,
            "appearance":generate_appearance(),
        })
    riders.sort(key=lambda r: r["overall"], reverse=True)
    return riders

# ── Wheel Decomposition ───────────────────────────────────────────────────────

def decompose_wheels(value):
    et    = round((value/WHEELS_DIVISOR)*8)
    tens  = et//80; et -= tens*80
    fives = et//40; et -= fives*40
    ones  = et//8;  frac = et%8
    return int(tens), int(fives), int(ones), int(frac)

# ── Visual Constants ──────────────────────────────────────────────────────────

APP_BG     = "#1a1a2e"
CARD_BG    = "#16213e"
ACCENT     = "#e94560"
BORDER     = "#0f3460"
TEXT_DIM   = "#7a7a9a"
TEXT_LIGHT = "#ffffff"
GOLD       = "#ffd700"
DIM_WHEEL  = "#1e1e3a"
ROW_ALT_A  = "#16213e"
ROW_ALT_B  = "#182744"
MARKET_ON  = "#ff6b6b"
MARKET_OFF = "#53a8b6"
TAB_ACT    = "#e94560"
TAB_INACT  = "#0f3460"
TACTICS_HL = "#4ecca3"
TRAIN_HL   = "#f9a826"
STAFF_HL   = "#b388ff"
STAGES_HL  = "#64b5f6"   # NEW – accent colour for the Stages tab
PROGRESS_GOOD    = "#00e676"
PROGRESS_NEUTRAL = "#ffeb3b"

WHEEL_UNIT = "#5b9bd5"
WHEEL_FIVE = "#e8a020"
WHEEL_TEN  = "#c84040"

W_D      = 14
W_GAP    = 3
SKILL_CH = 18
HEAD_W   = 50
HEAD_H   = 56
HEAD_W_L = 72
HEAD_H_L = 82

TRAIN_ROW_H = 36
TRAIN_CB_W  = 50

def _compute_skill_canvas_w():
    best = W_D
    for v in range(1, SKILL_CEILING+1):
        t, f, o, fr = decompose_wheels(v)
        n = t + f + o + (1 if fr else 0)
        if n == 0: continue
        w = n*(W_D+W_GAP) - W_GAP
        best = max(best, w)
    return best + 4

SKILL_CANVAS_W = _compute_skill_canvas_w()

def overall_color(v):
    if v >= 50: return "#00e676"
    if v >= 42: return "#76ff03"
    if v >= 34: return "#ffeb3b"
    if v >= 26: return "#ff9800"
    return "#f44336"

def level_color(lv):
    colors = {1:"#9e9e9e", 2:"#4fc3f7", 3:"#81c784", 4:"#ffd54f", 5:"#ff7043"}
    return colors.get(lv, "#ffffff")

# ══════════════════════════════════════════════════════════════════════════════
#  Tour de France Stage Data
# ══════════════════════════════════════════════════════════════════════════════

# Stage type constants
STAGE_SPRINT      = "Sprint"
STAGE_MOUNTAIN    = "Mountain"
STAGE_TIME_TRIAL  = "Time Trial"
STAGE_HILLY       = "Hilly"

# Mountain category constants  (HC = hors catégorie, hardest)
CAT_HC  = "HC"
CAT_1   = "Cat.1"
CAT_2   = "Cat.2"
CAT_3   = "Cat.3"
CAT_4   = "Cat.4"

# Colour map for mountain categories used in the profile canvas
CAT_COLORS = {
    CAT_HC: "#ff4444",
    CAT_1:  "#ff8800",
    CAT_2:  "#ffcc00",
    CAT_3:  "#88dd00",
    CAT_4:  "#44bbff",
}

# Points awarded at intermediate sprints (positions 1-3)
SPRINT_PTS  = [20, 13, 8]

# Points awarded at mountain summits per category (positions 1-3)
MOUNTAIN_PTS = {
    CAT_HC: [20, 15, 12, 10, 8, 6, 4, 2],   # top 8 score
    CAT_1:  [10,  8,  6,  4,  2],
    CAT_2:  [ 5,  3,  2,  1],
    CAT_3:  [ 2,  1],
    CAT_4:  [ 1],
}


class TourDeFrance:
    """
    Container for ten realistic Tour de France stage definitions.

    Each stage dict contains:
        number          int   – stage number (1–10)
        departure       str   – start town
        arrival         str   – finish town
        distance_km     float – total stage distance in kilometres
        stage_type      str   – one of STAGE_* constants
        description     str   – brief narrative
        height_profile  list  – [(km, elevation_m), …] sampled points
        climbs          list  – [{"name", "km", "cat", "elevation_m"}, …]
        sprint_points   list  – [{"name", "km"}, …]  intermediate sprints
        mountain_bonus  list  – same as climbs (summit bonus locations)
    """

    STAGES = [
        # ── Stage 1 – Monaco → Nice, Individual Time Trial ───────────────────
        {
            "number": 1,
            "departure": "Monaco",
            "arrival": "Nice",
            "distance_km": 29.2,
            "stage_type": STAGE_TIME_TRIAL,
            "description": (
                "The Tour opens with an individual time trial along the Côte "
                "d'Azur. Riders leave the principality of Monaco — the race's "
                "only foreign departure — and tackle the steep Col d'Èze before "
                "a technical descent into Nice. Pure time trialists will gain "
                "early seconds, but the climb rewards lighter riders too."
            ),
            "height_profile": [
                (0, 10), (4, 30), (8, 180), (11, 350), (14, 507),
                (18, 320), (22, 130), (26, 50), (29.2, 30),
            ],
            "climbs": [
                {"name": "Col d'Èze", "km": 14, "cat": CAT_2, "elevation_m": 507},
            ],
            "sprint_points": [],
            "mountain_bonus": [
                {"name": "Col d'Èze", "km": 14, "cat": CAT_2, "elevation_m": 507},
            ],
        },

        # ── Stage 2 – Nice → Barcelonnette, Mountain ─────────────────────────
        {
            "number": 2,
            "departure": "Nice",
            "arrival": "Barcelonnette",
            "distance_km": 186.0,
            "stage_type": STAGE_MOUNTAIN,
            "description": (
                "The first road stage plunges straight into the Southern Alps. "
                "After following the Var valley the peloton tackles the Col de "
                "Valberg before a long descent to Guillaumes. The hors-catégorie "
                "Col de la Cayolle at over 2 300 m provides the day's decisive "
                "test, with the finish in the Ubaye valley at Barcelonnette."
            ),
            "height_profile": [
                (0, 20), (15, 100), (30, 350), (45, 700), (58, 1100),
                (70, 1450), (78, 1669), (88, 1100), (100, 800),
                (115, 1100), (130, 1650), (145, 2100), (155, 2326),
                (165, 1700), (178, 1300), (186, 1132),
            ],
            "climbs": [
                {"name": "Col de Valberg",     "km": 78,  "cat": CAT_1,  "elevation_m": 1669},
                {"name": "Col de la Cayolle",  "km": 155, "cat": CAT_HC, "elevation_m": 2326},
            ],
            "sprint_points": [
                {"name": "Puget-Théniers Sprint", "km": 35},
            ],
            "mountain_bonus": [
                {"name": "Col de Valberg",     "km": 78,  "cat": CAT_1,  "elevation_m": 1669},
                {"name": "Col de la Cayolle",  "km": 155, "cat": CAT_HC, "elevation_m": 2326},
            ],
        },

        # ── Stage 3 – Barcelonnette → Briançon, Mountain ─────────────────────
        {
            "number": 3,
            "departure": "Barcelonnette",
            "arrival": "Briançon",
            "distance_km": 168.0,
            "stage_type": STAGE_MOUNTAIN,
            "description": (
                "A second consecutive Alpine marathon. The Col de Vars opens "
                "proceedings with 18 km of steady climbing to 2 109 m, followed "
                "by a fast descent to Guillestre. The mythical Col d'Izoard — "
                "with its lunar Casse Déserte landscape — is the summit of the "
                "day at 2 360 m before the plunge into the garrison town of "
                "Briançon, the highest city in France."
            ),
            "height_profile": [
                (0, 1132), (10, 1200), (20, 1450), (30, 1750),
                (42, 2109), (52, 1650), (62, 1200), (68, 1050),
                (80, 1250), (92, 1550), (105, 1850), (118, 2150),
                (125, 2360), (135, 1900), (148, 1550), (160, 1380),
                (168, 1326),
            ],
            "climbs": [
                {"name": "Col de Vars",    "km": 42,  "cat": CAT_1,  "elevation_m": 2109},
                {"name": "Col d'Izoard",   "km": 125, "cat": CAT_HC, "elevation_m": 2360},
            ],
            "sprint_points": [
                {"name": "Guillestre Sprint", "km": 60},
            ],
            "mountain_bonus": [
                {"name": "Col de Vars",    "km": 42,  "cat": CAT_1,  "elevation_m": 2109},
                {"name": "Col d'Izoard",   "km": 125, "cat": CAT_HC, "elevation_m": 2360},
            ],
        },

        # ── Stage 4 – Pau → Cauterets-Cambasque, Mountain ────────────────────
        {
            "number": 4,
            "departure": "Pau",
            "arrival": "Cauterets-Cambasque",
            "distance_km": 152.0,
            "stage_type": STAGE_MOUNTAIN,
            "description": (
                "After an overnight transfer from the Alps, the race resumes "
                "in the Pyrenean capital of Pau. The hors-catégorie Col "
                "d'Aubisque at 1 709 m provides a brutal introduction, "
                "followed by a sweeping descent through the Soulor pass. "
                "The finish climbs to 1 355 m at the ski station of "
                "Cauterets-Cambasque — a short but vicious finale averaging "
                "8% over the final 6 km."
            ),
            "height_profile": [
                (0, 180), (15, 300), (30, 600), (42, 1000), (52, 1400),
                (62, 1709), (72, 1474), (82, 850), (92, 550),
                (105, 620), (118, 780), (130, 950), (142, 1180),
                (152, 1355),
            ],
            "climbs": [
                {"name": "Col d'Aubisque",        "km": 62,  "cat": CAT_HC, "elevation_m": 1709},
                {"name": "Col du Soulor",         "km": 72,  "cat": CAT_2,  "elevation_m": 1474},
                {"name": "Cauterets-Cambasque",   "km": 152, "cat": CAT_1,  "elevation_m": 1355},
            ],
            "sprint_points": [
                {"name": "Argelès-Gazost Sprint", "km": 90},
            ],
            "mountain_bonus": [
                {"name": "Col d'Aubisque",        "km": 62,  "cat": CAT_HC, "elevation_m": 1709},
                {"name": "Col du Soulor",         "km": 72,  "cat": CAT_2,  "elevation_m": 1474},
                {"name": "Cauterets-Cambasque",   "km": 152, "cat": CAT_1,  "elevation_m": 1355},
            ],
        },

        # ── Stage 5 – Cauterets-Cambasque → Bagnères-de-Luchon, Mountain ─────
        {
            "number": 5,
            "departure": "Cauterets-Cambasque",
            "arrival": "Bagnères-de-Luchon",
            "distance_km": 167.0,
            "stage_type": STAGE_MOUNTAIN,
            "description": (
                "The queen stage of the Pyrenees. Riders descend to "
                "Luz-Saint-Sauveur before facing the legendary Col du Tourmalet "
                "— at 2 115 m the highest paved road in the French Pyrenees. "
                "Two further categorised climbs, the Col d'Aspin and Col de "
                "Peyresourde, ensure no respite. Total elevation gain exceeds "
                "4 800 m over a relentless 167 km."
            ),
            "height_profile": [
                (0, 1355), (12, 710), (25, 1000), (38, 1500),
                (52, 2115), (65, 1100), (78, 850), (88, 1200),
                (95, 1490), (105, 720), (120, 950), (135, 1350),
                (142, 1569), (155, 900), (167, 630),
            ],
            "climbs": [
                {"name": "Col du Tourmalet",   "km": 52,  "cat": CAT_HC, "elevation_m": 2115},
                {"name": "Col d'Aspin",        "km": 95,  "cat": CAT_2,  "elevation_m": 1490},
                {"name": "Col de Peyresourde", "km": 142, "cat": CAT_1,  "elevation_m": 1569},
            ],
            "sprint_points": [
                {"name": "Arreau Sprint", "km": 108},
            ],
            "mountain_bonus": [
                {"name": "Col du Tourmalet",   "km": 52,  "cat": CAT_HC, "elevation_m": 2115},
                {"name": "Col d'Aspin",        "km": 95,  "cat": CAT_2,  "elevation_m": 1490},
                {"name": "Col de Peyresourde", "km": 142, "cat": CAT_1,  "elevation_m": 1569},
            ],
        },

        # ── Stage 6 – Bagnères-de-Luchon → Toulouse, Sprint ──────────────────
        {
            "number": 6,
            "departure": "Bagnères-de-Luchon",
            "arrival": "Toulouse",
            "distance_km": 175.0,
            "stage_type": STAGE_SPRINT,
            "description": (
                "A transitional stage from mountains to plain. The Col des Ares "
                "provides one last kick of climbing before the road flattens "
                "through the Comminges and onto the Garonne plain. The final "
                "50 km are arrow-straight, giving sprint teams plenty of room "
                "to organise a high-speed bunch finish in the Pink City."
            ),
            "height_profile": [
                (0, 630), (10, 680), (20, 740), (28, 797),
                (40, 480), (55, 380), (75, 310), (95, 260),
                (115, 220), (135, 190), (155, 165), (175, 141),
            ],
            "climbs": [
                {"name": "Col des Ares", "km": 28, "cat": CAT_3, "elevation_m": 797},
            ],
            "sprint_points": [
                {"name": "Saint-Gaudens Sprint", "km": 45},
                {"name": "Muret Sprint",         "km": 150},
            ],
            "mountain_bonus": [
                {"name": "Col des Ares", "km": 28, "cat": CAT_3, "elevation_m": 797},
            ],
        },

        # ── Stage 7 – Toulouse → Carcassonne, Sprint ─────────────────────────
        {
            "number": 7,
            "departure": "Toulouse",
            "arrival": "Carcassonne",
            "distance_km": 178.0,
            "stage_type": STAGE_SPRINT,
            "description": (
                "A flat stage through the Lauragais, following the old Canal du "
                "Midi trade route between the two historic cities. Breakaway "
                "artists may try their luck on the endless straight roads, but "
                "the sprinters' teams will control the race. Crosswinds in the "
                "open Aude valley could split the peloton in the final hour."
            ),
            "height_profile": [
                (0, 141), (25, 175), (50, 200), (75, 220),
                (100, 210), (125, 190), (150, 160), (178, 111),
            ],
            "climbs": [],
            "sprint_points": [
                {"name": "Castelnaudary Sprint", "km": 85},
                {"name": "Trèbes Sprint",        "km": 155},
            ],
            "mountain_bonus": [],
        },

        # ── Stage 8 – Orléans → Chartres, Hilly ──────────────────────────────
        {
            "number": 8,
            "departure": "Orléans",
            "arrival": "Chartres",
            "distance_km": 134.0,
            "stage_type": STAGE_HILLY,
            "description": (
                "After a transfer from the south, the race heads into the gentle "
                "hills of the Perche. Two fourth-category côtes will animate the "
                "day's breakaway, while the rolling terrain makes a pure sprint "
                "unlikely. An attacking puncheur or a small group may well stay "
                "clear to the line in the shadow of Chartres cathedral."
            ),
            "height_profile": [
                (0, 108), (15, 125), (30, 155), (42, 190),
                (52, 245), (62, 175), (72, 200), (82, 240),
                (92, 195), (105, 210), (118, 175), (134, 142),
            ],
            "climbs": [
                {"name": "Côte de Beaumont-les-Autels", "km": 52, "cat": CAT_4, "elevation_m": 245},
                {"name": "Côte de Thiron-Gardais",      "km": 82, "cat": CAT_4, "elevation_m": 240},
            ],
            "sprint_points": [
                {"name": "Brou Sprint", "km": 65},
            ],
            "mountain_bonus": [
                {"name": "Côte de Beaumont-les-Autels", "km": 52, "cat": CAT_4, "elevation_m": 245},
                {"name": "Côte de Thiron-Gardais",      "km": 82, "cat": CAT_4, "elevation_m": 240},
            ],
        },

        # ── Stage 9 – Chartres → Chartres, Individual Time Trial ─────────────
        {
            "number": 9,
            "departure": "Chartres",
            "arrival": "Chartres",
            "distance_km": 25.5,
            "stage_type": STAGE_TIME_TRIAL,
            "description": (
                "The penultimate stage is a flat individual time trial looping "
                "through the Beauce wheat fields around Chartres. With barely "
                "15 m of elevation variation, this is a pure test of sustained "
                "power and aerodynamics. GC contenders within a minute of the "
                "yellow jersey can still overturn the standings on this course."
            ),
            "height_profile": [
                (0, 142), (5, 146), (10, 140), (15, 148),
                (20, 138), (25.5, 142),
            ],
            "climbs": [],
            "sprint_points": [],
            "mountain_bonus": [],
        },

        # ── Stage 10 – Chartres → Paris Champs-Élysées, Sprint ───────────────
        {
            "number": 10,
            "departure": "Chartres",
            "arrival": "Paris Champs-Élysées",
            "distance_km": 128.0,
            "stage_type": STAGE_SPRINT,
            "description": (
                "The traditional grand finale. The peloton rides ceremonially "
                "through the Île-de-France countryside with champagne toasts "
                "before the race ignites on the cobbled Champs-Élysées circuit. "
                "Eight laps around the Arc de Triomphe produce one of cycling's "
                "most prestigious sprint victories. The yellow jersey is "
                "celebrated on the most famous avenue in the world."
            ),
            "height_profile": [
                (0, 142), (20, 135), (40, 120), (60, 100),
                (80, 80), (100, 60), (115, 45), (128, 35),
            ],
            "climbs": [],
            "sprint_points": [
                {"name": "Rambouillet Sprint",          "km": 55},
                {"name": "Champs-Élysées Sprint",       "km": 120},
            ],
            "mountain_bonus": [],
        },
    ]

    @classmethod
    def get_stage(cls, number):
        """Return stage dict for the given stage number (1-based)."""
        for s in cls.STAGES:
            if s["number"] == number:
                return s
        return None

    @classmethod
    def all_stages(cls):
        return list(cls.STAGES)

# ══════════════════════════════════════════════════════════════════════════════
#  Race Simulation Engine
# ══════════════════════════════════════════════════════════════════════════════

class RaceSimulation:
    """Agent-based race simulation driven by rider skills and stage terrain."""

    TICK_MS   = 50
    
    ACCEL     = 500
    GROUP_GAP = 0.12

    INTENSITY_SPEED = {
        "Conservative": 0.93, "Moderate": 1.00,
        "Aggressive": 1.06,   "All-Out": 1.12,
    }
    INTENSITY_DRAIN = {
        "Conservative": 0.0020, "Moderate": 0.0040,
        "Aggressive": 0.0070,   "All-Out": 0.0105,
    }

    # Drafting: how strongly a slower rider is nudged toward the rider ahead.
    # Flat blend is applied when |gradient| <= 1.5 %; climb blend otherwise.
    _DRAFT_FLAT  = 0.35
    _DRAFT_CLIMB = 0.10

    # Sprint activation: km from finish or from an intermediate sprint point.
    _SPRINT_ZONE_FINISH = 8.0
    _SPRINT_ZONE_INTER  = 1.0

    # Acceleration energy cost coefficient (energy units per (km/h/s) per tick).
    _ACCEL_DRAIN = 0.0008

    def __init__(self, stage, tactics):
        self.stage    = stage
        self.total_km = stage["distance_km"]
        self.profile  = stage["height_profile"]
        self.elapsed  = 0.0
        self.running  = False
        self.finished = False
        self.agents   = []
        self.is_tt    = (stage["stage_type"] == STAGE_TIME_TRIAL)

        # Pre-compute intermediate sprint kilometre positions for quick lookup.
        self._sprint_kms = [sp["km"]
                            for sp in stage.get("sprint_points", [])]

        # Sort riders by overall (lowest starts first in TT, like real life)
        valid = [t for t in tactics if t.get("rider") is not None]
        if self.is_tt:
            valid.sort(key=lambda t: t["rider"]["overall"])

        for i, t in enumerate(valid):
            r = t.get("rider")
            if r is None:
                continue
            # In TT mode, each rider starts 60s apart
            start_offset = i * 60.0 if self.is_tt else 0.0
            self.agents.append({
                "rider":       r,
                "task":        t["task"],
                "intensity":   t["intensity"],
                "km":          0.0,
                "energy":      100.0,
                "speed":       0.0,
                "prev_speed":  0.0,
                "done":        False,
                "finish_time": None,
                "race_time":   None,     # TT: finish_time - start_time
                "start_time":  start_offset,
                "started":     not self.is_tt,  # non-TT riders start immediately
                "name":        f'{r["first_name"]} {r["last_name"]}',
            })

    # ── Terrain helpers ───────────────────────────────────────────────────────

    def _elevation(self, km):
        p = self.profile
        if km <= p[0][0]:  return p[0][1]
        if km >= p[-1][0]: return p[-1][1]
        for i in range(len(p) - 1):
            k1, e1 = p[i]; k2, e2 = p[i + 1]
            if k1 <= km <= k2:
                frac = (km - k1) / (k2 - k1) if k2 != k1 else 0
                return e1 + frac * (e2 - e1)
        return p[-1][1]

    def _gradient(self, km):
        p = self.profile
        if km <= p[0][0] or km >= p[-1][0]:
            return 0.0
        for i in range(len(p) - 1):
            k1, e1 = p[i]; k2, e2 = p[i + 1]
            if k1 <= km <= k2:
                d = (k2 - k1) * 1000
                return ((e2 - e1) / d) * 100 if d > 0 else 0
        return 0.0

    # ── Sprint-zone detection ─────────────────────────────────────────────────

    def _in_sprint_zone(self, km):
        """Return True when the rider is inside a sprint-bonus activation zone."""
        if self.total_km - km <= self._SPRINT_ZONE_FINISH:
            return True
        for skm in self._sprint_kms:
            if abs(km - skm) <= self._SPRINT_ZONE_INTER:
                return True
        return False

    # ── Main simulation step ──────────────────────────────────────────────────

    def step(self):
        if self.finished:
            return

        dt = self.ACCEL * (self.TICK_MS / 1000.0)
        self.elapsed += dt

        # ── 0. Start riders whose start_time has been reached (TT mode) ──────
        if self.is_tt:
            for a in self.agents:
                if not a["started"] and self.elapsed >= a["start_time"]:
                    a["started"] = True

        # ── 1. Compute blended speed for every active agent ───────────────────
        for a in self.agents:
            if a["done"] or not a["started"]:
                a["speed"] = 0.0
                continue

            g  = self._gradient(a["km"])
            sk = a["rider"]["skills"]

            # Normalise all skills to 0.0–1.0
            n_climb = sk["Climbing"]   / 200.0
            n_tt    = sk["Time Trial"] / 200.0
            n_spr   = sk["Sprinting"]  / 200.0
            n_desc  = sk["Descending"] / 200.0
            n_end   = sk["Endurance"]  / 200.0
            n_rec   = sk["Recovery"]   / 200.0
            n_tac   = sk["Tactics"]    / 200.0

            # Base speed: 35 + endurance contribution (0–5 km/h)
            base = 35.0 + n_end * 5.0

            if self.is_tt:
                # ── TIME TRIAL speed blending ─────────────────────────────
                if g > 1.5:
                    # TT climb: 55% TT, 45% Climbing
                    skill_factor = n_tt * 0.55 + n_climb * 0.45
                    gradient_penalty = max(0.30, 1.0 - g * 0.048)
                    sp = base * gradient_penalty * (0.60 + skill_factor * 0.55)

                elif g < -1.5:
                    # TT descent: 40% TT, 40% Descending, 10% Endurance, 10% Tactics
                    skill_factor = n_tt * 0.40 + n_desc * 0.40 + n_end * 0.10 + n_tac * 0.10
                    desc_bonus = min(abs(g) * 0.9, 18)
                    sp = base + desc_bonus * (0.50 + skill_factor * 0.65)

                else:
                    # TT flat: 80% TT, 10% Endurance, 10% Tactics
                    skill_factor = n_tt * 0.80 + n_end * 0.10 + n_tac * 0.10
                    sp = base * (0.80 + skill_factor * 0.40)

            else:
                # ── ROAD STAGE speed blending ─────────────────────────────
                if g > 1.5:
                    # Road climb: 75% Climbing, 10% TT, 10% Endurance, 5% Tactics
                    skill_factor = n_climb * 0.75 + n_tt * 0.10 + n_end * 0.10 + n_tac * 0.05
                    gradient_penalty = max(0.25, 1.0 - g * 0.052)
                    sp = base * gradient_penalty * (0.58 + skill_factor * 0.58)

                elif g < -1.5:
                    # Road descent: 75% Descending, 5% Endurance, 20% Tactics
                    skill_factor = n_desc * 0.75 + n_end * 0.05 + n_tac * 0.20
                    desc_bonus = min(abs(g) * 1.0, 20)
                    sp = base + desc_bonus * (0.45 + skill_factor * 0.70)

                elif self._in_sprint_zone(a["km"]):
                    # Road sprint zone: 75% Sprinting, 10% TT, 10% Endurance, 5% Tactics
                    skill_factor = n_spr * 0.75 + n_tt * 0.10 + n_end * 0.10 + n_tac * 0.05
                    sp = base * (0.82 + skill_factor * 0.38)

                else:
                    # Road flat: 70% TT, 15% Endurance, 15% Tactics
                    skill_factor = n_tt * 0.70 + n_end * 0.15 + n_tac * 0.15
                    sp = base * (0.82 + skill_factor * 0.38)

            # ── Energy and intensity multipliers (all stages) ─────────────
            energy_factor = 0.55 + 0.45 * (a["energy"] / 100.0)
            sp *= energy_factor
            sp *= self.INTENSITY_SPEED.get(a["intensity"], 1.0)
            sp  = max(5.0, min(sp, 85.0))
            a["speed"] = sp

        # ── 2. Drafting nudge – ONLY for non-TT stages ───────────────────────
        if not self.is_tt:
            ordered = sorted(
                [a for a in self.agents if not a["done"] and a["started"]],
                key=lambda a: a["km"], reverse=True)
            for i in range(1, len(ordered)):
                behind = ordered[i]
                ahead  = ordered[i - 1]
                g = self._gradient(behind["km"])
                blend = self._DRAFT_FLAT if abs(g) <= 1.5 else self._DRAFT_CLIMB
                if behind["speed"] < ahead["speed"]:
                    behind["speed"] = (behind["speed"]
                                       + blend * (ahead["speed"] - behind["speed"]))

        # ── 3. Advance position and drain energy ──────────────────────────────
        for a in self.agents:
            if a["done"] or not a["started"]:
                continue

            sp = a["speed"]
            a["km"] = min(self.total_km, a["km"] + sp * (dt / 3600.0))

            # Base drain from intensity setting
            dr = self.INTENSITY_DRAIN.get(a["intensity"], 0.004)

            # Gradient amplification on uphills
            g = self._gradient(a["km"])
            if g > 0:
                dr *= (1.0 + g * 0.12)

            # TT: no drafting means higher base effort
            if self.is_tt:
                dr *= 1.12

            # Recovery skill reduces drain by up to 30%
            n_rec = a["rider"]["skills"]["Recovery"] / 200.0
            dr *= (1.0 - n_rec * 0.30)

            # Endurance skill reduces drain by up to 15%
            n_end = a["rider"]["skills"]["Endurance"] / 200.0
            dr *= (1.0 - n_end * 0.15)

            # Tactics skill reduces drain by up to 10% (pacing intelligence)
            n_tac = a["rider"]["skills"]["Tactics"] / 200.0
            dr *= (1.0 - n_tac * 0.10)

            # Acceleration energy cost
            delta_v = abs(sp - a["prev_speed"])
            accel   = delta_v / dt if dt > 0 else 0.0
            dr += self._ACCEL_DRAIN * accel

            a["energy"]     = max(0.0, a["energy"] - dr * dt)
            a["prev_speed"] = sp

            if a["km"] >= self.total_km:
                a["done"]        = True
                a["finish_time"] = self.elapsed
                a["race_time"]   = self.elapsed - a["start_time"]

        # Check completion
        all_started = all(a["started"] for a in self.agents)
        all_done    = all(a["done"] for a in self.agents if a["started"])
        if all_started and all_done:
            self.finished = True

    # ── Post-step queries ─────────────────────────────────────────────────────

    def groups(self):
        if self.is_tt:
            return self._tt_standings()
        ordered = sorted(self.agents, key=lambda a: a["km"], reverse=True)
        if not ordered:
            return []
        grps, cur = [], [ordered[0]]
        for a in ordered[1:]:
            if cur[-1]["km"] - a["km"] < self.GROUP_GAP:
                cur.append(a)
            else:
                grps.append(cur); cur = [a]
        grps.append(cur)
        return grps

    def _tt_standings(self):
        """Return a flat list of agents sorted by current race time (TT mode)."""
        active = []
        for a in self.agents:
            if not a["started"]:
                continue
            if a["done"]:
                race_t = a["race_time"]
            else:
                race_t = self.elapsed - a["start_time"]
            active.append((race_t, a))
        # Sort by effective race time per km covered (faster = better)
        # For fair ranking: use race_time if done, else project time to current km
        def sort_key(item):
            rt, ag = item
            if ag["done"]:
                return (0, ag["race_time"])  # finished riders ranked first by time
            # On-road riders: estimate pace (time per km) — lower is better
            if ag["km"] > 0.1:
                pace = rt / ag["km"]
                projected = pace * self.total_km
            else:
                projected = 999999.0
            return (1, projected)  # unfinished riders ranked after finishers

        active.sort(key=sort_key)
        return active

    def leader_km(self):
        return max((a["km"] for a in self.agents if a["started"]), default=0.0)

    @staticmethod
    def fmt_time(secs):
        h, rem = divmod(int(secs), 3600)
        m, s   = divmod(rem, 60)
        return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"

    def results(self):
        if self.is_tt:
            done = sorted([a for a in self.agents if a["done"]],
                          key=lambda a: a["race_time"])
        else:
            done = sorted([a for a in self.agents if a["done"]],
                          key=lambda a: a["finish_time"])
        dnf  = [a for a in self.agents if not a["done"]]
        return done, dnf

# ══════════════════════════════════════════════════════════════════════════════
#  Application
# ══════════════════════════════════════════════════════════════════════════════

class CyclingManagerApp:

    SORT_KEYS = [("Rating","overall"),("Value","value"),
                 ("Name","name"),("Age","age")]

    def __init__(self, root):
        self.root         = root
        self.root.title("Cycling Manager")
        self.root.geometry("1440x820")
        self.root.configure(bg=APP_BG)
        self.root.resizable(True, True)
        self.team_name    = tk.StringVar()
        self.manager_name = tk.StringVar()
        self.riders       = []
        self.sort_field   = "overall"
        self.sort_asc     = False
        self.active_tab   = "team"
        self.tab_buttons  = {}
        self.used_names   = set()

        # Track which stage detail panel is open (None = all collapsed)
        self._expanded_stage = None

        self.race_tactics = [{"rider": None, "task": RACE_TASKS[1],
                              "intensity": INTENSITY_LEVELS[1]}
                             for _ in range(RACE_LINEUP_SIZE)]

        self.coach_levels        = dict(DEFAULT_COACH_LEVELS)
        self.training_selections = {skill: set() for skill in SKILL_NAMES}
        self.rider_assigned_skill= {}
        self.training_checkboxes = {}

        self.staff = {}
        
        self.budget = STARTING_BUDGET
        self.current_sponsor = None       # key into SPONSORS dict
        self.finance_log = []             # list of {"week":int, "type":str, "category":str, "amount":int, "description":str}
        self.current_week = 1
        
        self.race_sim = None
        self._race_after_id = None

        self._setup_styles()
        self.show_welcome_screen()

    # ── Styles ────────────────────────────────────────────────────────────────

    def _setup_styles(self):
        s = ttk.Style(); s.theme_use("clam")
        s.configure("Title.TLabel",     font=("Helvetica",28,"bold"),
                    foreground=ACCENT,      background=APP_BG)
        s.configure("Sub.TLabel",       font=("Helvetica",14),
                    foreground="#c4c4c4",   background=APP_BG)
        s.configure("Bar.TLabel",       font=("Helvetica",11),
                    foreground="#c4c4c4",   background=CARD_BG)
        s.configure("BarHead.TLabel",   font=("Helvetica",16,"bold"),
                    foreground=ACCENT,      background=CARD_BG)
        s.configure("Big.TButton",      font=("Helvetica",14,"bold"),
                    foreground="white",     background=ACCENT, padding=(30,12))
        s.map("Big.TButton", background=[("active","#c81e45")])
        s.configure("Sm.TButton",       font=("Helvetica",10,"bold"),
                    foreground="white",     background=BORDER, padding=(10,5))
        s.map("Sm.TButton",  background=[("active","#1a4a8a")])
        s.configure("Upgrade.TButton",  font=("Helvetica",10,"bold"),
                    foreground="white",     background="#4a2080", padding=(10,5))
        s.map("Upgrade.TButton", background=[("active","#6a30b0")])
        s.configure("TacticsHead.TLabel",font=("Helvetica",14,"bold"),
                    foreground=TACTICS_HL,  background=CARD_BG)
        s.configure("TrainHead.TLabel", font=("Helvetica",14,"bold"),
                    foreground=TRAIN_HL,    background=CARD_BG)
        s.configure("StaffHead.TLabel", font=("Helvetica",14,"bold"),
                    foreground=STAFF_HL,    background=CARD_BG)
        # NEW style for Stages heading label
        s.configure("StagesHead.TLabel",font=("Helvetica",14,"bold"),
                    foreground=STAGES_HL,   background=CARD_BG)
        s.configure("SponsorHead.TLabel",font=("Helvetica",14,"bold"),
                    foreground="#f9a826",    background=CARD_BG)
        s.configure("FinanceHead.TLabel",font=("Helvetica",14,"bold"),
                    foreground="#4fc3f7",    background=CARD_BG)

    def _clear(self):
        for w in self.root.winfo_children(): w.destroy()

    # ── Colour helpers ────────────────────────────────────────────────────────

    @staticmethod
    def _darken(hex_col, factor):
        r,g,b = int(hex_col[1:3],16),int(hex_col[3:5],16),int(hex_col[5:7],16)
        return f"#{int(r*factor):02x}{int(g*factor):02x}{int(b*factor):02x}"

    # ── Head drawing ──────────────────────────────────────────────────────────

    def _draw_head(self, parent, app, bg, size="small"):
        w = HEAD_W_L if size == "large" else HEAD_W
        h = HEAD_H_L if size == "large" else HEAD_H
        scale = h / HEAD_H

        cv = tk.Canvas(parent, width=w, height=h, bg=bg, highlightthickness=0)

        sk  = app["skin"]
        hc  = app["hair_color"]
        ec  = app["eye_color"]
        bd  = app["beard"]
        hs  = app["hair_style"]
        thr = app["thick_brows"]
        gender = app.get("gender", "male")

        sk_dark   = self._darken(sk, 0.80)
        brow_col  = hc if hc not in ("#F0F0E8","#d4b896","#c8c8c8","#a0a0a0","#e0e0e0") else "#888888"
        beard_col = self._darken(hc, 0.45) if hc not in ("#F0F0E8","#d4b896","#c8c8c8","#a0a0a0","#e0e0e0") else "#909090"

        def sc(v): return int(v * scale)

        if hs == "short":
            cv.create_oval(sc(5),sc(2),sc(45),sc(27),  fill=hc,outline="")
            cv.create_rectangle(sc(5),sc(14),sc(11),sc(26),  fill=hc,outline="")
            cv.create_rectangle(sc(39),sc(14),sc(45),sc(26), fill=hc,outline="")
        elif hs == "medium":
            cv.create_oval(sc(4),sc(2),sc(46),sc(27),  fill=hc,outline="")
            cv.create_rectangle(sc(4),sc(14),sc(10),sc(40),  fill=hc,outline="")
            cv.create_rectangle(sc(40),sc(14),sc(46),sc(40), fill=hc,outline="")
        elif hs == "long":
            cv.create_oval(sc(4),sc(2),sc(46),sc(27),  fill=hc,outline="")
            cv.create_rectangle(sc(3),sc(14),sc(9),sc(56),   fill=hc,outline="")
            cv.create_rectangle(sc(41),sc(14),sc(47),sc(56), fill=hc,outline="")
        elif hs == "curly":
            for i in range(6):
                cv.create_oval(sc(4+i*7),sc(0),sc(15+i*7),sc(16),fill=hc,outline="")
            cv.create_oval(sc(4),sc(5),sc(46),sc(24),fill=hc,outline="")

        if gender == "female" and hs in ("long","medium"):
            cv.create_rectangle(sc(3),sc(10),sc(47),sc(15),
                                fill=self._darken(hc,0.70),outline="")

        cv.create_oval(sc(0),sc(22),sc(9),sc(34),   fill=sk,outline=sk_dark)
        cv.create_oval(sc(41),sc(22),sc(50),sc(34), fill=sk,outline=sk_dark)
        cv.create_oval(sc(6),sc(5),sc(44),sc(52),   fill=sk,outline=sk_dark)

        if bd == "full":
            cv.create_arc(sc(6),sc(5),sc(44),sc(52), start=0,extent=-180,
                          fill=beard_col,outline="",style="chord")
            cv.create_oval(sc(6),sc(5),sc(44),sc(33),fill=sk,outline="")
        elif bd == "goatee":
            cv.create_oval(sc(17),sc(38),sc(33),sc(54),fill=beard_col,outline="")
        elif bd == "stubble":
            stubble = self._darken(sk,0.84)
            cv.create_arc(sc(8),sc(28),sc(42),sc(52),start=0,extent=-180,
                          fill=stubble,outline="",style="chord")

        for ex in (11,28):
            cv.create_oval(sc(ex),sc(21),sc(ex+11),sc(30),fill="white",outline="#555555")
            cv.create_oval(sc(ex+2),sc(22),sc(ex+9),sc(29),fill=ec,outline="")
            cv.create_oval(sc(ex+3),sc(24),sc(ex+8),sc(28),fill="#111111",outline="")
            cv.create_oval(sc(ex+4),sc(24),sc(ex+6),sc(26),fill="white",outline="")
            if gender == "female":
                cv.create_line(sc(ex),sc(21),sc(ex-2),sc(18),fill="#111111",width=1)
                cv.create_line(sc(ex+11),sc(21),sc(ex+13),sc(18),fill="#111111",width=1)

        bw = int(3*scale) if thr else int(2*scale)
        bw = max(1, bw)
        cv.create_line(sc(11),sc(19),sc(22),sc(17),fill=brow_col,width=bw,capstyle="round")
        cv.create_line(sc(28),sc(17),sc(39),sc(19),fill=brow_col,width=bw,capstyle="round")

        nose_col = self._darken(sk,0.84)
        cv.create_oval(sc(21),sc(31),sc(29),sc(37),fill=nose_col,outline="")
        cv.create_oval(sc(19),sc(34),sc(23),sc(37),fill=self._darken(sk,0.76),outline="")
        cv.create_oval(sc(27),sc(34),sc(31),sc(37),fill=self._darken(sk,0.76),outline="")

        mouth_col = self._darken(sk,0.55)
        cv.create_arc(sc(14),sc(37),sc(36),sc(51),
                      start=0,extent=-180,style="arc",outline=mouth_col,width=2)

        return cv

    # ── Welcome ───────────────────────────────────────────────────────────────

    def show_welcome_screen(self):
        self._clear()
        wrap = tk.Frame(self.root, bg=APP_BG)
        wrap.place(relx=0.5, rely=0.5, anchor="center")
        ttk.Label(wrap, text="🚴  Cycling Manager",
                  style="Title.TLabel").pack(pady=(0,6))
        ttk.Label(wrap, text="Build your dream team and conquer the peloton",
                  style="Sub.TLabel").pack(pady=(0,36))
        form = tk.Frame(wrap, bg=CARD_BG, padx=40, pady=30,
                        highlightbackground=BORDER, highlightthickness=2)
        form.pack()
        entries = []
        for lbl, var in [("Team Name",self.team_name),
                         ("Manager Name",self.manager_name)]:
            tk.Label(form, text=lbl, font=("Helvetica",11),
                     fg="#c4c4c4", bg=CARD_BG).pack(anchor="w", pady=(0,4))
            e = ttk.Entry(form, textvariable=var, width=34, font=("Helvetica",13))
            e.pack(pady=(0,16), ipady=4); entries.append(e)
        ttk.Button(form, text="Create Team", style="Big.TButton",
                   command=self._create_team).pack(pady=(8,0))
        entries[0].focus_set()
        self.root.bind("<Return>", lambda _: self._create_team())

    def _create_team(self):
        if not self.team_name.get().strip() or not self.manager_name.get().strip():
            messagebox.showwarning("Missing Info",
                "Please enter both a team name and a manager name.")
            return
        self.riders = generate_team(20)
        for r in self.riders:
            self.used_names.add(f'{r["first_name"]} {r["last_name"]}')
        self.staff = generate_initial_staff(self.used_names)
        self.root.unbind("<Return>")
        self.show_team_screen()

    # ── Main Shell ────────────────────────────────────────────────────────────

    def show_team_screen(self):
        self._clear()
        self._build_top_bar()
        self._build_tab_bar()
        self.content = tk.Frame(self.root, bg=APP_BG)
        self.content.pack(fill="both", expand=True)
        self._switch_tab("team")

    def _build_top_bar(self):
        bar = tk.Frame(self.root, bg=CARD_BG)
        bar.pack(fill="x")
        r1 = tk.Frame(bar, bg=CARD_BG)
        r1.pack(fill="x", padx=16, pady=(10,2))
        ttk.Label(r1, text=f"🚴  {self.team_name.get()}",
                  style="BarHead.TLabel").pack(side="left")
        ttk.Label(r1, text=f"Manager: {self.manager_name.get()}",
                  style="Bar.TLabel").pack(side="left", padx=(30,0))
        self.stats_label = ttk.Label(r1, style="Bar.TLabel", text="")
        self.stats_label.pack(side="right")
        self._update_top_bar_stats()

    def _update_top_bar_stats(self):
        if not self.riders: return
        total_val = sum(r["value"]   for r in self.riders)
        avg_ovr   = round(sum(r["overall"] for r in self.riders)/len(self.riders),1)
        avg_age   = round(sum(r["age"]     for r in self.riders)/len(self.riders),1)
        staff_weekly = sum(s["salary_weekly"] for s in self.staff.values())
        sponsor_name = SPONSORS[self.current_sponsor]["name"] if self.current_sponsor else "None"
        self.stats_label.configure(
            text=(f"Riders: {len(self.riders)}  |  Avg Rating: {avg_ovr}"
                  f"  |  Avg Age: {avg_age}  |  Total Value: €{total_val:,}"
                  f"  |  Staff: €{staff_weekly:,}/wk"
                  f"  |  Budget: €{self.budget:,}"
                  f"  |  Sponsor: {sponsor_name}"))
        
        # ── Finance Tracking ──────────────────────────────────────────────────────

    def _record_transaction(self, category, amount, description, tx_type=None):
        """Record a financial transaction. amount>0 = income, amount<0 = expense."""
        if tx_type is None:
            tx_type = "income" if amount >= 0 else "expense"
        self.finance_log.append({
            "week": self.current_week,
            "type": tx_type,
            "category": category,
            "amount": amount,
            "description": description,
        })
        self.budget += amount

    def _process_weekly_finances(self):
        """Call this once per week to apply recurring income and expenses."""
        # Sponsor weekly payment
        if self.current_sponsor:
            sp = SPONSORS[self.current_sponsor]
            self._record_transaction(
                "Sponsor Income", sp["weekly_payment"],
                f'{sp["name"]} weekly payment')

        # Staff salaries (weekly)
        for role_key, member in self.staff.items():
            role = STAFF_ROLES[role_key]
            cost = member["salary_weekly"]
            self._record_transaction(
                "Staff Salary", -cost,
                f'{role["title"]}: {member["first_name"]} {member["last_name"]}')

        self._update_top_bar_stats()

    def _process_race_result_bonus(self, position, rider_name):
        """Award sponsor bonus based on race finishing position."""
        if not self.current_sponsor:
            return
        sp = SPONSORS[self.current_sponsor]
        bonus = 0
        if position == 1:
            bonus = sp["win_bonus"]
            desc = f'Race win bonus – {rider_name}'
        elif position <= 3:
            bonus = sp["podium_bonus"]
            desc = f'Podium bonus (P{position}) – {rider_name}'
        elif position <= 10:
            bonus = sp["top10_bonus"]
            desc = f'Top-10 bonus (P{position}) – {rider_name}'
        if bonus > 0:
            self._record_transaction("Sponsor Bonus", bonus, desc)

    def _get_weekly_summary(self):
        """Return a dict of {week: {"income": int, "expenses": int, "items": [...]}}."""
        summary = {}
        for entry in self.finance_log:
            w = entry["week"]
            if w not in summary:
                summary[w] = {"income": 0, "expenses": 0, "items": []}
            if entry["amount"] >= 0:
                summary[w]["income"] += entry["amount"]
            else:
                summary[w]["expenses"] += abs(entry["amount"])
            summary[w]["items"].append(entry)
        return summary

    def _advance_week(self):
        """Advance to the next week, processing finances."""
        self._process_weekly_finances()
        self.current_week += 1
        self._update_top_bar_stats()

    def _build_tab_bar(self):
        tab_bar = tk.Frame(self.root, bg=CARD_BG)
        tab_bar.pack(fill="x")
        tog = tk.Frame(tab_bar, bg=CARD_BG)
        tog.pack(side="left", padx=16, pady=6)
        tabs = [("My Team","team"),("Transfer Market","market"),
                ("Race Tactics","tactics"),("Training","training"),
                ("Staff","staff"),("Sponsors","sponsors"),
                ("Finances","finances"),("Stages","stages"),("Race","race")]
        for label, key in tabs:
            btn = tk.Label(tog, text=label, font=("Helvetica",11,"bold"),
                           fg=TEXT_LIGHT, bg=TAB_INACT,
                           padx=14, pady=5, cursor="hand2")
            btn.pack(side="left", padx=(0,4))
            btn.bind("<Button-1>", lambda e, k=key: self._switch_tab(k))
            self.tab_buttons[key] = btn
        self.sort_frame = tk.Frame(tab_bar, bg=CARD_BG)
        self.sort_frame.pack(side="left", padx=(30,0), pady=6)
        tk.Label(self.sort_frame, text="Sort by:", font=("Helvetica",10),
                 fg=TEXT_DIM, bg=CARD_BG).pack(side="left")
        self.sort_btns = {}
        for txt, field in self.SORT_KEYS:
            btn = tk.Label(self.sort_frame, text=txt,
                           font=("Helvetica",10,"bold"),
                           fg=TEXT_DIM, bg=CARD_BG, cursor="hand2", padx=8)
            btn.pack(side="left", padx=(6,0))
            btn.bind("<Button-1>", lambda e, f=field: self._toggle_sort(f))
            self.sort_btns[field] = btn
        self._update_sort_labels()

    def _switch_tab(self, key):
        self.active_tab = key
        for k, b in self.tab_buttons.items():
            b.configure(bg=TAB_ACT if k==key else TAB_INACT)
        no_sort = ("market","tactics","training","staff","stages","race","sponsors","finances")
        if key in no_sort: self.sort_frame.pack_forget()
        else: self.sort_frame.pack(side="left", padx=(30,0), pady=6)
        if self._race_after_id is not None:
            self.root.after_cancel(self._race_after_id)
            self._race_after_id = None
        for w in self.content.winfo_children(): w.destroy()
        self._update_top_bar_stats()
        dispatch = {
            "team":     self._build_team_list,
            "market":   self._build_market_list,
            "tactics":  self._build_tactics_tab,
            "training": self._build_training_tab,
            "staff":    self._build_staff_tab,
            "sponsors": self._build_sponsors_tab,
            "finances": self._build_finances_tab,
            "stages":   self._build_stages_tab,
            "race":     self._build_race_tab,
        }
        dispatch[key](self.content)

    # ── Sorting ───────────────────────────────────────────────────────────────

    def _sorted_riders(self):
        f = self.sort_field
        if   f=="name":  key,nr = lambda r:r["last_name"].lower(), False
        elif f=="age":   key,nr = lambda r:r["age"],               False
        elif f=="value": key,nr = lambda r:r["value"],             True
        else:            key,nr = lambda r:r["overall"],            True
        rev = (not self.sort_asc) if nr else self.sort_asc
        return sorted(self.riders, key=key, reverse=rev)

    def _toggle_sort(self, field):
        self.sort_asc = (not self.sort_asc) if self.sort_field==field else False
        self.sort_field = field
        self._update_sort_labels()
        if self.active_tab=="team":
            for w in self.content.winfo_children(): w.destroy()
            self._build_team_list(self.content)

    def _update_sort_labels(self):
        for field, btn in self.sort_btns.items():
            base = next(t for t,f in self.SORT_KEYS if f==field)
            if field==self.sort_field:
                btn.configure(text=base+(" ▲" if self.sort_asc else " ▼"), fg=ACCENT)
            else:
                btn.configure(text=base, fg=TEXT_DIM)

    # ── Scroll Area ───────────────────────────────────────────────────────────

    def _make_scroll_area(self, parent):
        canvas = tk.Canvas(parent, bg=APP_BG, highlightthickness=0)
        sb     = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        inner  = tk.Frame(canvas, bg=APP_BG)
        inner.bind("<Configure>",
                   lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0,0), window=inner, anchor="nw")
        canvas.configure(yscrollcommand=sb.set)
        canvas.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")
        canvas.bind_all("<MouseWheel>",
            lambda e: canvas.yview_scroll(int(-1*(e.delta/120)),"units"))
        return inner

    # ── Team List ─────────────────────────────────────────────────────────────

    def _build_team_list(self, parent):
        inner = self._make_scroll_area(parent)
        for idx, rider in enumerate(self._sorted_riders()):
            bg = ROW_ALT_A if idx%2==0 else ROW_ALT_B
            self._build_rider_row(inner, rider, bg)

    def _build_rider_row(self, parent, rider, bg):
        row = tk.Frame(parent, bg=bg)
        row.pack(fill="x", padx=8, pady=1)

        hf = tk.Frame(row, bg=bg)
        hf.pack(side="left", padx=(8,4), pady=4)
        self._draw_head(hf, rider["appearance"], bg).pack()

        left = tk.Frame(row, bg=bg, width=240)
        left.pack(side="left", fill="y", padx=(4,0))
        left.pack_propagate(False)

        top = tk.Frame(left, bg=bg)
        top.pack(fill="x", pady=(8,0))
        tk.Label(top, text=str(rider["overall"]),
                 font=("Helvetica",13,"bold"),
                 fg=overall_color(rider["overall"]),
                 bg=bg, width=4, anchor="w").pack(side="left")
        tk.Label(top, text=f'{rider["first_name"]} {rider["last_name"]}',
                 font=("Helvetica",11,"bold"), fg=TEXT_LIGHT, bg=bg).pack(side="left")

        bot = tk.Frame(left, bg=bg)
        bot.pack(fill="x", pady=(2,6))
        tk.Label(bot, text=f'Age {rider["age"]}',
                 font=("Helvetica",9), fg=TEXT_DIM, bg=bg).pack(side="left")
        tk.Label(bot, text=f'€{rider["value"]:,}',
                 font=("Helvetica",9,"bold"), fg=GOLD, bg=bg).pack(side="left", padx=(10,0))

        tk.Frame(row, bg=BORDER, width=1).pack(side="left", fill="y", padx=8, pady=4)

        sf = tk.Frame(row, bg=bg)
        sf.pack(side="left", fill="y", pady=4)
        cl = tk.Frame(sf, bg=bg); cl.pack(side="left", fill="y", padx=(0,20))
        cr = tk.Frame(sf, bg=bg); cr.pack(side="left", fill="y")
        for s in SKILL_COL_LEFT:  self._draw_skill_line(cl, s, rider["skills"][s], bg)
        for s in SKILL_COL_RIGHT: self._draw_skill_line(cr, s, rider["skills"][s], bg)

        tk.Frame(row, bg=BORDER, width=1).pack(side="left", fill="y", padx=8, pady=4)

        mf = tk.Frame(row, bg=bg, width=140)
        mf.pack(side="left", fill="y", padx=(4,8))
        mf.pack_propagate(False)
        self._build_market_widget(mf, rider, bg)

    # ── Skill line & wheel canvas ─────────────────────────────────────────────

    def _draw_skill_line(self, parent, skill_name, value, bg):
        line = tk.Frame(parent, bg=bg)
        line.pack(fill="x", pady=1)
        tk.Label(line, text=skill_name, font=("Helvetica",9),
                 fg=TEXT_DIM, bg=bg, width=12, anchor="w").pack(side="left")
        self._make_wheel_canvas(line, value, bg).pack(side="left", padx=(2,0))

    def _make_wheel_canvas(self, parent, value, bg):
        cv = tk.Canvas(parent, width=SKILL_CANVAS_W, height=SKILL_CH,
                       bg=bg, highlightthickness=0)
        if value <= 0: return cv
        tens, fives, ones, frac = decompose_wheels(value)
        x = 0; y = (SKILL_CH-W_D)//2

        def solid(cx, col, label=None):
            cv.create_oval(cx,y,cx+W_D,y+W_D, fill=col,outline=col)
            if label:
                cv.create_text(cx+W_D//2,y+W_D//2, text=label,
                               font=("Arial",6 if label=="10" else 7,"bold"), fill=bg)

        def partial(cx, eighths):
            fw = max(1,int(round((eighths/8)*W_D)))
            cv.create_oval(cx,y,cx+W_D,y+W_D, fill=DIM_WHEEL,outline=WHEEL_UNIT,width=1)
            cv.create_rectangle(cx+1,y+1,cx+fw,y+W_D-1, fill=WHEEL_UNIT,outline="")
            cv.create_oval(cx,y,cx+W_D,y+W_D, fill="",outline=WHEEL_UNIT,width=1)

        for _ in range(tens):  solid(x,WHEEL_TEN,"10"); x+=W_D+W_GAP
        for _ in range(fives): solid(x,WHEEL_FIVE,"5"); x+=W_D+W_GAP
        for _ in range(ones):  solid(x,WHEEL_UNIT);     x+=W_D+W_GAP
        if frac:               partial(x,frac)
        return cv

    # ── Market Widget ─────────────────────────────────────────────────────────

    def _build_market_widget(self, parent, rider, bg):
        for w in parent.winfo_children(): w.destroy()
        wrap = tk.Frame(parent, bg=bg)
        wrap.place(relx=0.5, rely=0.5, anchor="center")
        if rider["on_market"]:
            tk.Label(wrap, text=f'€{rider["asking_price"]:,}',
                     font=("Helvetica",8), fg=MARKET_ON, bg=bg).pack()
            lbl = tk.Label(wrap, text="✕ Remove",
                           font=("Helvetica",9,"bold"), fg=MARKET_ON, bg=bg, cursor="hand2")
            lbl.pack(pady=(2,0))
            lbl.bind("<Button-1>",
                     lambda e,r=rider,p=parent: self._remove_from_market(r,p,bg))
        else:
            lbl = tk.Label(wrap, text="⇧ Sell",
                           font=("Helvetica",9,"bold"), fg=MARKET_OFF, bg=bg, cursor="hand2")
            lbl.pack()
            lbl.bind("<Button-1>",
                     lambda e,r=rider,p=parent: self._put_on_market(r,p,bg))

    def _put_on_market(self, rider, container, bg):
        dlg = tk.Toplevel(self.root)
        dlg.title("Set Asking Price"); dlg.geometry("340x190")
        dlg.configure(bg=CARD_BG); dlg.resizable(False,False); dlg.grab_set()
        base = rider["value"]
        lo = int(round(base*TRANSFER_MIN_MULT/100)*100)
        hi = int(round(base*TRANSFER_MAX_MULT/100)*100)
        tk.Label(dlg, text=f'{rider["first_name"]} {rider["last_name"]}',
                 font=("Helvetica",12,"bold"), fg=TEXT_LIGHT, bg=CARD_BG).pack(pady=(16,4))
        tk.Label(dlg, text=f'Allowed range: €{lo:,} – €{hi:,}',
                 font=("Helvetica",10), fg=TEXT_DIM, bg=CARD_BG).pack(pady=(0,10))
        pv = tk.StringVar(value=str(base))
        entry = ttk.Entry(dlg, textvariable=pv, width=16,
                          font=("Helvetica",13), justify="center")
        entry.pack(ipady=3)
        def confirm():
            try:    price = int(round(int(pv.get())/100)*100)
            except: messagebox.showwarning("Invalid","Enter a valid number.",parent=dlg); return
            if not (lo <= price <= hi):
                messagebox.showwarning("Out of range",
                    f"Price must be between €{lo:,} and €{hi:,}.",parent=dlg); return
            rider["on_market"]=True; rider["asking_price"]=price
            dlg.destroy(); self._build_market_widget(container, rider, bg)
        ttk.Button(dlg, text="Confirm", style="Big.TButton", command=confirm).pack(pady=(12,0))
        entry.focus_set(); dlg.bind("<Return>", lambda _: confirm())

    def _remove_from_market(self, rider, container, bg):
        rider["on_market"]=False; rider["asking_price"]=0
        self._build_market_widget(container, rider, bg)

    # ── Transfer Market List ──────────────────────────────────────────────────

    def _build_market_list(self, parent):
        listed = [r for r in self.riders if r["on_market"]]
        inner  = self._make_scroll_area(parent)
        if not listed:
            tk.Label(inner, text="No riders are currently listed for transfer.",
                     font=("Helvetica",13), fg=TEXT_DIM, bg=APP_BG).pack(pady=40)
            return
        for idx, rider in enumerate(listed):
            bg = ROW_ALT_A if idx%2==0 else ROW_ALT_B
            self._build_market_row(inner, rider, bg)

    def _build_market_row(self, parent, rider, bg):
        row = tk.Frame(parent, bg=bg)
        row.pack(fill="x", padx=8, pady=1)
        hf = tk.Frame(row, bg=bg)
        hf.pack(side="left", padx=(8,4), pady=4)
        self._draw_head(hf, rider["appearance"], bg).pack()
        left = tk.Frame(row, bg=bg, width=260)
        left.pack(side="left", fill="y", padx=(4,0))
        left.pack_propagate(False)
        top = tk.Frame(left, bg=bg); top.pack(fill="x", pady=(8,0))
        tk.Label(top, text=f'{rider["first_name"]} {rider["last_name"]}',
                 font=("Helvetica",11,"bold"), fg=TEXT_LIGHT, bg=bg).pack(side="left")
        bot = tk.Frame(left, bg=bg); bot.pack(fill="x", pady=(2,6))
        tk.Label(bot, text=f'Age {rider["age"]}',
                 font=("Helvetica",9), fg=TEXT_DIM, bg=bg).pack(side="left")
        tk.Label(bot, text=f'Value: €{rider["value"]:,}',
                 font=("Helvetica",9,"bold"), fg=GOLD, bg=bg).pack(side="left", padx=(10,0))
        tk.Label(bot, text=self.team_name.get(),
                 font=("Helvetica",9,"italic"), fg=MARKET_OFF, bg=bg).pack(side="left", padx=(10,0))
        tk.Frame(row, bg=BORDER, width=1).pack(side="left", fill="y", padx=8, pady=4)
        sf = tk.Frame(row, bg=bg); sf.pack(side="left", fill="y", pady=4)
        cl = tk.Frame(sf, bg=bg); cl.pack(side="left", fill="y", padx=(0,20))
        cr = tk.Frame(sf, bg=bg); cr.pack(side="left", fill="y")
        for s in SKILL_COL_LEFT:  self._draw_skill_line(cl, s, rider["skills"][s], bg)
        for s in SKILL_COL_RIGHT: self._draw_skill_line(cr, s, rider["skills"][s], bg)
        tk.Frame(row, bg=BORDER, width=1).pack(side="left", fill="y", padx=8, pady=4)
        pf = tk.Frame(row, bg=bg, width=160)
        pf.pack(side="left", fill="y", padx=(8,8))
        pf.pack_propagate(False)
        wrap = tk.Frame(pf, bg=bg)
        wrap.place(relx=0.5, rely=0.5, anchor="center")
        asking = rider["asking_price"]
        pct = (asking-rider["value"])/rider["value"]*100
        tk.Label(wrap, text=f'€{asking:,}',
                 font=("Helvetica",11,"bold"), fg=MARKET_ON, bg=bg).pack()
        if abs(pct)<0.5: pt,pc="at value",TEXT_DIM
        elif pct>0:      pt,pc=f"+{pct:.1f}% above","#ff9800"
        else:            pt,pc=f"{pct:.1f}% below","#00e676"
        tk.Label(wrap, text=pt, font=("Helvetica",9), fg=pc, bg=bg).pack(pady=(2,0))

    # ── Race Tactics Tab ──────────────────────────────────────────────────────

    def _build_tactics_tab(self, parent):
        inner = self._make_scroll_area(parent)
        hf = tk.Frame(inner, bg=CARD_BG, padx=20, pady=15)
        hf.pack(fill="x", padx=12, pady=(12,8))
        ttk.Label(hf, text="⚙  Race Lineup & Tactics", style="TacticsHead.TLabel").pack(anchor="w")
        tk.Label(hf, text="Select 10 riders. Only ONE may be Protected Leader.",
                 font=("Helvetica",10), fg=TEXT_DIM, bg=CARD_BG).pack(anchor="w", pady=(4,0))
        ch = tk.Frame(inner, bg=BORDER)
        ch.pack(fill="x", padx=12, pady=(8,2))
        for txt,w,px in [("Slot",5,8),("Rider",28,20),("Task",18,30),("Intensity",14,20)]:
            tk.Label(ch, text=txt, font=("Helvetica",9,"bold"),
                     fg=TEXT_DIM, bg=BORDER, width=w).pack(side="left", padx=(px,0))
        self.tactic_widgets = []
        for i in range(RACE_LINEUP_SIZE):
            bg = ROW_ALT_A if i%2==0 else ROW_ALT_B
            self._build_tactics_row(inner, i, bg)
        bf = tk.Frame(inner, bg=APP_BG)
        bf.pack(fill="x", padx=12, pady=(16,20))
        ttk.Button(bf, text="✓  Confirm Tactics", style="Big.TButton",
                   command=self._confirm_tactics).pack(side="left", padx=8)
        self.tactics_status = tk.Label(bf, text="", font=("Helvetica",10),
                                        fg=TACTICS_HL, bg=APP_BG)
        self.tactics_status.pack(side="left", padx=(20,0))

    def _build_tactics_row(self, parent, slot_idx, bg):
        row = tk.Frame(parent, bg=bg)
        row.pack(fill="x", padx=12, pady=1)
        tk.Label(row, text=f"#{slot_idx+1}", font=("Helvetica",11,"bold"),
                 fg=ACCENT, bg=bg, width=4).pack(side="left", padx=(8,12), pady=10)
        rider_names = ["-- Select Rider --"] + [
            f'{r["first_name"]} {r["last_name"]} ({r["overall"]})'
            for r in sorted(self.riders, key=lambda x:x["overall"], reverse=True)]
        rider_var = tk.StringVar()
        cur = self.race_tactics[slot_idx].get("rider")
        if cur:
            disp = f'{cur["first_name"]} {cur["last_name"]} ({cur["overall"]})'
            rider_var.set(disp if disp in rider_names else "-- Select Rider --")
        else:
            rider_var.set("-- Select Rider --")
        ttk.Combobox(row, textvariable=rider_var, values=rider_names,
                     state="readonly", width=26, font=("Helvetica",10)).pack(side="left", padx=(0,20), pady=8)
        task_var = tk.StringVar(value=self.race_tactics[slot_idx]["task"])
        ttk.Combobox(row, textvariable=task_var, values=RACE_TASKS,
                     state="readonly", width=16, font=("Helvetica",10)).pack(side="left", padx=(0,20), pady=8)
        int_var = tk.StringVar(value=self.race_tactics[slot_idx]["intensity"])
        ttk.Combobox(row, textvariable=int_var, values=INTENSITY_LEVELS,
                     state="readonly", width=12, font=("Helvetica",10)).pack(side="left", padx=(0,10), pady=8)
        self.tactic_widgets.append({"slot":slot_idx,"rider_var":rider_var,
                                    "task_var":task_var,"intensity_var":int_var})

    def _confirm_tactics(self):
        selected, errors, leader_count, leader_slots = [], [], 0, []
        for w in self.tactic_widgets:
            slot = w["slot"]+1
            rs, task = w["rider_var"].get(), w["task_var"].get()
            if task==LEADER_TASK: leader_count+=1; leader_slots.append(slot)
            if rs=="-- Select Rider --": errors.append(f"Slot #{slot}: No rider selected"); continue
            rname = rs.rsplit(" (",1)[0]
            robj  = next((r for r in self.riders
                          if f'{r["first_name"]} {r["last_name"]}'==rname), None)
            if not robj:    errors.append(f"Slot #{slot}: Rider not found"); continue
            if rname in selected: errors.append(f"Slot #{slot}: {rname} already selected"); continue
            selected.append(rname)
            self.race_tactics[w["slot"]]={"rider":robj,"task":task,"intensity":w["intensity_var"].get()}
        if leader_count>1:
            errors.insert(0,f"Only ONE Protected Leader allowed! Slots: {', '.join(f'#{s}' for s in leader_slots)}")
        elif leader_count==0:
            errors.insert(0,"You must designate exactly one Protected Leader")
        if errors:
            messagebox.showwarning("Tactics Incomplete","Please fix:\n\n"+"\n".join(errors))
            self.tactics_status.configure(text="⚠ Errors found", fg=MARKET_ON)
        else:
            self.tactics_status.configure(text="✓ Tactics saved!", fg=TACTICS_HL)
            summary = "Race lineup:\n\n"
            for i,t in enumerate(self.race_tactics):
                r=t["rider"]
                summary+=f'#{i+1} {r["first_name"]} {r["last_name"]} – {t["task"]} ({t["intensity"]})'
                if t["task"]==LEADER_TASK: summary+=" ★"
                summary+="\n"
            messagebox.showinfo("Tactics Confirmed", summary)

    # ── Training Tab ──────────────────────────────────────────────────────────

    def _build_training_tab(self, parent):
        self.training_selections  = {skill: set() for skill in SKILL_NAMES}
        self.rider_assigned_skill = {}
        self.training_checkboxes  = {}
        self.capacity_labels      = {}
        inner = self._make_scroll_area(parent)

        hf = tk.Frame(inner, bg=CARD_BG, padx=20, pady=15)
        hf.pack(fill="x", padx=12, pady=(12,8))
        ttk.Label(hf, text="🏋  Training Center", style="TrainHead.TLabel").pack(anchor="w")
        tk.Label(hf, text="Each rider trains ONE skill per session. Capacity depends on coach level.",
                 font=("Helvetica",10), fg=TEXT_DIM, bg=CARD_BG).pack(anchor="w", pady=(4,0))

        cf = tk.Frame(inner, bg=CARD_BG, padx=15, pady=12)
        cf.pack(fill="x", padx=12, pady=(8,12))
        tk.Label(cf, text="Coaching Staff", font=("Helvetica",11,"bold"),
                 fg=TRAIN_HL, bg=CARD_BG).pack(anchor="w", pady=(0,8))
        cg = tk.Frame(cf, bg=CARD_BG); cg.pack(fill="x")
        for idx,(ck,cd) in enumerate(self._coach_iter()):
            lv   = self.coach_levels[ck]
            li   = TRAINER_LEVELS[lv]
            cell = tk.Frame(cg, bg=CARD_BG, padx=8)
            cell.grid(row=idx//3, column=idx%3, padx=10, pady=4, sticky="w")
            tk.Label(cell, text=cd["name"], font=("Helvetica",9,"bold"),
                     fg=TEXT_LIGHT, bg=CARD_BG).pack(anchor="w")
            tk.Label(cell, text=f'{li["name"]} (Lv.{lv}) – {li["capacity"]} riders/skill',
                     font=("Helvetica",8), fg=TEXT_DIM, bg=CARD_BG).pack(anchor="w")
            tk.Label(cell, text=f'Skills: {", ".join(cd["skills"])}',
                     font=("Helvetica",8,"italic"), fg=MARKET_OFF, bg=CARD_BG).pack(anchor="w")

        gc = tk.Frame(inner, bg=APP_BG)
        gc.pack(fill="x", padx=12, pady=(8,4))
        hr = tk.Frame(gc, bg=BORDER); hr.pack(fill="x", pady=(0,2))
        nh = tk.Frame(hr, bg=BORDER, width=200, height=40); nh.pack(side="left", padx=(4,8))
        nh.pack_propagate(False)
        tk.Label(nh, text="Rider", font=("Helvetica",10,"bold"),
                 fg=TEXT_LIGHT, bg=BORDER, anchor="w").pack(side="left", padx=8, pady=8)

        skill_abbrevs = {
            "Climbing":"CLM","Sprinting":"SPR","Time Trial":"TT","Endurance":"END",
            "Tactics":"TAC","Recovery":"REC","Descending":"DES","Team Spirit":"TSP",
        }
        for skill in SKILL_NAMES:
            ck = get_coach_for_skill(skill)
            cap = TRAINER_LEVELS[self.coach_levels[ck]]["capacity"]
            sh = tk.Frame(hr, bg=BORDER, width=TRAIN_CB_W, height=40)
            sh.pack(side="left", padx=1); sh.pack_propagate(False)
            tk.Label(sh, text=skill_abbrevs[skill], font=("Helvetica",8,"bold"),
                     fg=TEXT_LIGHT, bg=BORDER).pack(pady=(4,0))
            cl = tk.Label(sh, text=f"0/{cap}", font=("Helvetica",7), fg=TACTICS_HL, bg=BORDER)
            cl.pack(pady=(0,4)); self.capacity_labels[skill]=cl

        sorted_riders = sorted(self.riders, key=lambda x:x["overall"], reverse=True)
        for ri,rider in enumerate(sorted_riders):
            bg = ROW_ALT_A if ri%2==0 else ROW_ALT_B
            self._build_training_row(gc, rider, ri, bg)

        bf = tk.Frame(inner, bg=APP_BG); bf.pack(fill="x", padx=12, pady=(16,8))
        ttk.Button(bf, text="🧪  Test Training", style="Big.TButton",
                   command=lambda: self._execute_training(sorted_riders)).pack(side="left", padx=8)
        tk.Button(bf, text="Clear All", font=("Helvetica",10),
                  fg=TEXT_LIGHT, bg=BORDER, cursor="hand2", padx=12, pady=4,
                  command=self._clear_training_selections).pack(side="left", padx=(16,0))

        rf = tk.Frame(inner, bg=CARD_BG, padx=15, pady=12)
        rf.pack(fill="x", padx=12, pady=(8,20))
        tk.Label(rf, text="Training Results", font=("Helvetica",11,"bold"),
                 fg=TRAIN_HL, bg=CARD_BG).pack(anchor="w", pady=(0,8))
        self.training_results_text = tk.Text(rf, height=12, width=90,
                                              bg=ROW_ALT_B, fg=TEXT_LIGHT,
                                              font=("Consolas",9), state="disabled",
                                              wrap="word", padx=10, pady=10)
        self.training_results_text.pack(fill="x")
        self.training_results_text.tag_configure("notable", foreground=PROGRESS_GOOD)
        self.training_results_text.tag_configure("normal",  foreground=PROGRESS_NEUTRAL)
        self.training_results_text.tag_configure("header",  foreground=TRAIN_HL,
                                                  font=("Consolas",10,"bold"))

    def _coach_iter(self):
        d = {
            "climbing":  {"name":"Climbing Coach",    "skills":["Climbing"]},
            "sprint":    {"name":"Sprint Coach",      "skills":["Sprinting"]},
            "time_trial":{"name":"Time Trial Coach",  "skills":["Time Trial"]},
            "physical":  {"name":"Physical Coach",    "skills":["Endurance","Recovery"]},
            "technical": {"name":"Technical Coach",   "skills":["Tactics","Descending","Team Spirit"]},
        }
        return d.items()

    def _build_training_row(self, parent, rider, rider_idx, bg):
        row = tk.Frame(parent, bg=bg, height=TRAIN_ROW_H)
        row.pack(fill="x", pady=1); row.pack_propagate(False)
        nf = tk.Frame(row, bg=bg, width=200, height=TRAIN_ROW_H)
        nf.pack(side="left", padx=(4,8)); nf.pack_propagate(False)
        ni = tk.Frame(nf, bg=bg); ni.place(relx=0, rely=0.5, anchor="w", x=8)
        tk.Label(ni, text=f'{rider["overall"]}', font=("Helvetica",10,"bold"),
                 fg=overall_color(rider["overall"]), bg=bg).pack(side="left", padx=(0,6))
        tk.Label(ni, text=f'{rider["first_name"]} {rider["last_name"]}',
                 font=("Helvetica",9), fg=TEXT_LIGHT, bg=bg).pack(side="left")
        tk.Label(ni, text=f'({rider["age"]})', font=("Helvetica",8),
                 fg=TEXT_DIM, bg=bg).pack(side="left", padx=(4,0))
        self.training_checkboxes[rider_idx]={}
        for skill in SKILL_NAMES:
            cbf = tk.Frame(row, bg=bg, width=TRAIN_CB_W, height=TRAIN_ROW_H)
            cbf.pack(side="left", padx=1); cbf.pack_propagate(False)
            var = tk.IntVar(value=0)
            cb  = tk.Checkbutton(cbf, variable=var, bg=bg, activebackground=bg,
                                 selectcolor=BORDER, highlightthickness=0, bd=0,
                                 command=lambda r=rider_idx,s=skill,v=var:
                                     self._on_training_checkbox_changed(r,s,v))
            cb.place(relx=0.5, rely=0.5, anchor="center")
            self.training_checkboxes[rider_idx][skill]={"var":var,"checkbox":cb}

    def _on_training_checkbox_changed(self, rider_idx, skill, var):
        ck  = get_coach_for_skill(skill)
        cap = TRAINER_LEVELS[self.coach_levels[ck]]["capacity"]
        if var.get()==1:
            if rider_idx in self.rider_assigned_skill:
                var.set(0)
                messagebox.showinfo("One Skill Per Rider",
                    f"Already training {self.rider_assigned_skill[rider_idx]}. Clear first.")
                return
            if len(self.training_selections[skill])>=cap:
                var.set(0)
                messagebox.showinfo("Capacity Reached",
                    f"Capacity for {skill} full ({cap} riders).")
                return
            self.training_selections[skill].add(rider_idx)
            self.rider_assigned_skill[rider_idx]=skill
            for os in SKILL_NAMES:
                if os!=skill:
                    self.training_checkboxes[rider_idx][os]["checkbox"].configure(state="disabled")
        else:
            self.training_selections[skill].discard(rider_idx)
            self.rider_assigned_skill.pop(rider_idx, None)
            for os in SKILL_NAMES:
                ock = get_coach_for_skill(os)
                ocap= TRAINER_LEVELS[self.coach_levels[ock]]["capacity"]
                ocur= len(self.training_selections[os])
                state = "normal" if (ocur<ocap or rider_idx in self.training_selections[os]) else "disabled"
                self.training_checkboxes[rider_idx][os]["checkbox"].configure(state=state)
        self._update_capacity_labels()
        self._update_checkbox_states()

    def _update_capacity_labels(self):
        for skill in SKILL_NAMES:
            ck  = get_coach_for_skill(skill)
            cap = TRAINER_LEVELS[self.coach_levels[ck]]["capacity"]
            cur = len(self.training_selections[skill])
            self.capacity_labels[skill].configure(
                text=f"{cur}/{cap}", fg=MARKET_ON if cur>=cap else TACTICS_HL)

    def _update_checkbox_states(self):
        for ri in self.training_checkboxes:
            rhs = ri in self.rider_assigned_skill
            for skill in SKILL_NAMES:
                ck   = get_coach_for_skill(skill)
                cap  = TRAINER_LEVELS[self.coach_levels[ck]]["capacity"]
                cur  = len(self.training_selections[skill])
                isel = ri in self.training_selections[skill]
                cb   = self.training_checkboxes[ri][skill]["checkbox"]
                if isel: state="normal"
                elif rhs: state="disabled"
                elif cur>=cap: state="disabled"
                else: state="normal"
                cb.configure(state=state)

    def _clear_training_selections(self):
        self.training_selections  = {skill:set() for skill in SKILL_NAMES}
        self.rider_assigned_skill = {}
        for ri in self.training_checkboxes:
            for skill in SKILL_NAMES:
                self.training_checkboxes[ri][skill]["var"].set(0)
                self.training_checkboxes[ri][skill]["checkbox"].configure(state="normal")
        self._update_capacity_labels()

    def _execute_training(self, sorted_riders):
        results, notable = [], []
        for skill in SKILL_NAMES:
            if not self.training_selections[skill]: continue
            ck   = get_coach_for_skill(skill)
            mult = TRAINER_LEVELS[self.coach_levels[ck]]["multiplier"]
            for ri in self.training_selections[skill]:
                rider = sorted_riders[ri]
                base  = random.randint(TRAINING_BASE_MIN, TRAINING_BASE_MAX)
                gain  = max(1, int(round(base * mult * get_training_age_multiplier(rider["age"]))))
                old   = rider["skills"][skill]
                new   = min(SKILL_CEILING, old+gain)
                act   = new-old
                if act>0:
                    rider["skills"][skill]=new
                    entry={"rider":f'{rider["first_name"]} {rider["last_name"]}',
                           "skill":skill,"old":old,"new":new,"gain":act,
                           "notable":act>=NOTABLE_PROGRESS_THRESHOLD}
                    results.append(entry)
                    if entry["notable"]: notable.append(entry)
        for r in self.riders:
            r["overall"]=calculate_overall(r["skills"])
            r["value"]  =calculate_value(r["skills"],r["age"])
        self._update_top_bar_stats()
        self._display_training_results(results, notable)
        self._clear_training_selections()

    def _display_training_results(self, results, notable):
        self.training_results_text.configure(state="normal")
        self.training_results_text.delete("1.0", tk.END)
        if not results:
            self.training_results_text.insert(tk.END,
                "No training executed. Select riders and skills first.")
        else:
            self.training_results_text.insert(tk.END,
                f"═══  TRAINING SESSION COMPLETE  ═══\n\n", "header")
            self.training_results_text.insert(tk.END,
                f"  Improvements: {len(results)} | Notable: {len(notable)}\n\n")
            if notable:
                self.training_results_text.insert(tk.END,"★ NOTABLE PROGRESS ★\n","notable")
                for r in notable:
                    self.training_results_text.insert(tk.END,
                        f"  ★ {r['rider']}: {r['skill']} {r['old']}→{r['new']} (+{r['gain']})\n","notable")
                self.training_results_text.insert(tk.END,"\n")
            self.training_results_text.insert(tk.END,"ALL RESULTS\n","header")
            for r in results:
                tag = "notable" if r["notable"] else "normal"
                self.training_results_text.insert(tk.END,
                    f"  {'★' if r['notable'] else '○'} {r['rider']}: "
                    f"{r['skill']} {r['old']}→{r['new']} (+{r['gain']})\n", tag)
        self.training_results_text.configure(state="disabled")

    # ══════════════════════════════════════════════════════════════════════════
    #  Staff Tab
    # ══════════════════════════════════════════════════════════════════════════

    def _build_staff_tab(self, parent):
        inner = self._make_scroll_area(parent)

        hf = tk.Frame(inner, bg=CARD_BG, padx=20, pady=15)
        hf.pack(fill="x", padx=12, pady=(12,8))
        ttk.Label(hf, text="👥  Staff Management", style="StaffHead.TLabel").pack(anchor="w")
        total_salary = sum(s["salary_weekly"] for s in self.staff.values())
        tk.Label(hf,
                 text=f"Total staff cost: €{total_salary:,}/week  ·  "
                      f"Upgrade staff to unlock better training outcomes and team services.",
                 font=("Helvetica",10), fg=TEXT_DIM, bg=CARD_BG).pack(anchor="w", pady=(4,0))

        roles = list(STAFF_ROLES.keys())
        grid  = tk.Frame(inner, bg=APP_BG)
        grid.pack(fill="x", padx=12, pady=(8,20))
        grid.columnconfigure(0, weight=1)
        grid.columnconfigure(1, weight=1)

        for idx, role_key in enumerate(roles):
            row_n = idx // 2
            col_n = idx  % 2
            cell  = tk.Frame(grid, bg=APP_BG)
            cell.grid(row=row_n, column=col_n, padx=10, pady=10, sticky="nsew")
            self._build_staff_card(cell, role_key)

    def _build_staff_card(self, parent, role_key):
        member = self.staff[role_key]
        role   = STAFF_ROLES[role_key]
        lv     = member["level"]
        lv_col = level_color(lv)
        is_max = lv >= MAX_STAFF_LEVEL

        card = tk.Frame(parent, bg=CARD_BG,
                        highlightbackground=lv_col, highlightthickness=2)
        card.pack(fill="both", expand=True)

        title_bar = tk.Frame(card, bg=BORDER, padx=10, pady=6)
        title_bar.pack(fill="x")
        tk.Label(title_bar, text=f'{role["icon"]}  {role["title"]}',
                 font=("Helvetica",11,"bold"), fg=lv_col, bg=BORDER).pack(side="left")
        tk.Label(title_bar,
                 text=f'{TRAINER_LEVELS[lv]["name"]}  (Lv {lv}/{MAX_STAFF_LEVEL})',
                 font=("Helvetica",9), fg=TEXT_DIM, bg=BORDER).pack(side="right")

        body = tk.Frame(card, bg=CARD_BG)
        body.pack(fill="x", padx=10, pady=10)
        body.columnconfigure(0, weight=1)
        body.columnconfigure(1, weight=0)
        body.columnconfigure(2, weight=1)

        cur_panel = tk.Frame(body, bg=CARD_BG)
        cur_panel.grid(row=0, column=0, sticky="nsew")
        self._render_staff_person(cur_panel, member, CARD_BG, label="Current")

        tk.Frame(body, bg=BORDER, width=2).grid(row=0, column=1,
                                                  sticky="ns", padx=10)

        cand_panel = tk.Frame(body, bg=CARD_BG)
        cand_panel.grid(row=0, column=2, sticky="nsew")
        if is_max:
            tk.Label(cand_panel, text="★  MAX LEVEL REACHED",
                     font=("Helvetica",10,"bold"), fg=GOLD, bg=CARD_BG).pack(pady=30)
        else:
            candidate = generate_staff_member(role_key, lv+1, set())
            self._render_staff_person(cand_panel, candidate, CARD_BG, label="Upgrade Preview")
            btn_frame = tk.Frame(card, bg=CARD_BG)
            btn_frame.pack(pady=(0,10))
            next_salary = weekly_salary(role["base_salary"] + lv * role["salary_per_level"])
            ttk.Button(
                btn_frame,
                text=f"⬆  Hire Lv {lv+1} {role['title']}  ·  €{next_salary:,}/wk",
                style="Upgrade.TButton",
                command=lambda rk=role_key, c=candidate: self._upgrade_staff(rk, c)
            ).pack(padx=10)

    def _render_staff_person(self, parent, member, bg, label=""):
        role   = STAFF_ROLES[member["role_key"]]
        lv     = member["level"]
        lv_col = level_color(lv)
        gender_sym = "♂" if member["gender"]=="male" else "♀"

        if label:
            tk.Label(parent, text=label, font=("Helvetica",8,"bold"),
                     fg=TEXT_DIM, bg=bg).pack(anchor="w", pady=(0,4))

        port_row = tk.Frame(parent, bg=bg)
        port_row.pack(anchor="w", pady=(0,6))

        self._draw_head(port_row, member["appearance"], bg, size="large").pack(side="left", padx=(0,10))

        info = tk.Frame(port_row, bg=bg)
        info.pack(side="left", anchor="w")

        tk.Label(info,
                 text=f'{member["first_name"]} {member["last_name"]}  {gender_sym}',
                 font=("Helvetica",10,"bold"), fg=TEXT_LIGHT, bg=bg).pack(anchor="w")
        tk.Label(info, text=f'Age {member["age"]}',
                 font=("Helvetica",9), fg=TEXT_DIM, bg=bg).pack(anchor="w")
        tk.Label(info,
                 text=f'{TRAINER_LEVELS[lv]["name"]}  (Level {lv})',
                 font=("Helvetica",9,"bold"), fg=lv_col, bg=bg).pack(anchor="w", pady=(4,0))
        tk.Label(info,
                 text=f'€{member["salary_weekly"]:,} / week',
                 font=("Helvetica",9), fg=GOLD, bg=bg).pack(anchor="w")

        ck = role.get("coach_key")
        if ck:
            mult = TRAINER_LEVELS[lv]["multiplier"]
            cap  = TRAINER_LEVELS[lv]["capacity"]
            tk.Label(info,
                     text=f'Training: {mult}× multiplier  ·  {cap} riders/skill',
                     font=("Helvetica",8,"italic"), fg=MARKET_OFF, bg=bg).pack(anchor="w", pady=(4,0))
        tk.Label(parent, text=role["description"],
                 font=("Helvetica",8), fg=TEXT_DIM, bg=bg,
                 wraplength=280, justify="left").pack(anchor="w")

    def _upgrade_staff(self, role_key, candidate):
        role     = STAFF_ROLES[role_key]
        old      = self.staff[role_key]
        old_name = f'{old["first_name"]} {old["last_name"]}'
        new_name = f'{candidate["first_name"]} {candidate["last_name"]}'

        confirm = messagebox.askyesno(
            "Confirm Upgrade",
            f'Replace {old_name} (Lv {old["level"]}) with {new_name} (Lv {candidate["level"]})?'
            f'\n\nNew salary: €{candidate["salary_weekly"]:,}/week'
            f'\n(+€{candidate["salary_weekly"]-old["salary_weekly"]:,}/week)',
        )
        if not confirm:
            return

        self.used_names.discard(old_name)
        self.used_names.add(new_name)
        self.staff[role_key] = candidate

        ck = role.get("coach_key")
        if ck:
            self.coach_levels[ck] = candidate["level"]

        self._update_top_bar_stats()

        for w in self.content.winfo_children(): w.destroy()
        self._build_staff_tab(self.content)

    # ══════════════════════════════════════════════════════════════════════════
    #  Race Simulation Tab
    # ══════════════════════════════════════════════════════════════════════════

    _RACE_PROF_W  = 1100
    _RACE_PROF_H  = 180
    _RACE_ML      = 50
    _RACE_MR      = 20
    _RACE_MT      = 16
    _RACE_MB      = 30

    def _build_race_tab(self, parent):
        inner = self._make_scroll_area(parent)
        self._race_inner = inner

        hf = tk.Frame(inner, bg=CARD_BG, padx=20, pady=15)
        hf.pack(fill="x", padx=12, pady=(12, 8))
        ttk.Label(hf, text="🏁  Race Simulation",
                  style="StagesHead.TLabel").pack(anchor="w")

        ctrl = tk.Frame(hf, bg=CARD_BG)
        ctrl.pack(fill="x", pady=(8, 0))
        tk.Label(ctrl, text="Stage:", font=("Helvetica", 10),
                 fg=TEXT_DIM, bg=CARD_BG).pack(side="left")
        stage_names = [
            f'Stage {s["number"]}: {s["departure"]} → {s["arrival"]} '
            f'({s["distance_km"]} km)'
            for s in TourDeFrance.all_stages()
        ]
        self._race_stage_var = tk.StringVar(value=stage_names[0])
        stage_cb = ttk.Combobox(ctrl, textvariable=self._race_stage_var,
                                values=stage_names, state="readonly",
                                width=52, font=("Helvetica", 10))
        stage_cb.pack(side="left", padx=(8, 16))
        stage_cb.bind("<<ComboboxSelected>>",
                      lambda e: self._draw_race_profile(self._selected_race_stage()))

        self._race_start_btn = ttk.Button(
            ctrl, text="▶  Start Race", style="Big.TButton",
            command=self._start_race)
        self._race_start_btn.pack(side="left")

        self._race_time_var = tk.StringVar(value="0:00:00")
        tk.Label(ctrl, textvariable=self._race_time_var,
                 font=("Helvetica", 14, "bold"),
                 fg=STAGES_HL, bg=CARD_BG).pack(side="left", padx=(20, 0))

        self._race_status_var = tk.StringVar(value="Ready")
        tk.Label(ctrl, textvariable=self._race_status_var,
                 font=("Helvetica", 10),
                 fg=TEXT_DIM, bg=CARD_BG).pack(side="left", padx=(16, 0))

        self._race_cv = tk.Canvas(
            inner, width=self._RACE_PROF_W, height=self._RACE_PROF_H,
            bg="#0d1b2a", highlightthickness=1,
            highlightbackground=BORDER)
        self._race_cv.pack(padx=12, pady=(8, 4))
        self._race_marker = None
        self._race_marker_label = None
        self._race_draw_w = (self._RACE_PROF_W - self._RACE_ML - self._RACE_MR)

        bottom = tk.Frame(inner, bg=APP_BG)
        bottom.pack(fill="x", padx=12, pady=(4, 8))

        grp_frame = tk.Frame(bottom, bg=CARD_BG, padx=10, pady=10,
                             highlightbackground=BORDER, highlightthickness=1)
        grp_frame.pack(side="left", fill="both", expand=True, padx=(0, 6))
        tk.Label(grp_frame, text="Groups & Gaps",
                 font=("Helvetica", 10, "bold"),
                 fg=STAGES_HL, bg=CARD_BG).pack(anchor="w", pady=(0, 6))
        self._race_grp_text = tk.Text(
            grp_frame, height=16, width=52, bg=ROW_ALT_B, fg=TEXT_LIGHT,
            font=("Consolas", 9), state="disabled", wrap="word",
            padx=10, pady=8)
        self._race_grp_text.pack(fill="both", expand=True)
        self._race_grp_text.tag_configure("leader", foreground=GOLD)
        self._race_grp_text.tag_configure("gap", foreground=ACCENT)
        self._race_grp_text.tag_configure("name", foreground=TEXT_LIGHT)
        self._race_grp_text.tag_configure("dim", foreground=TEXT_DIM)

        rider_frame = tk.Frame(bottom, bg=CARD_BG, padx=10, pady=10,
                               highlightbackground=BORDER, highlightthickness=1)
        rider_frame.pack(side="left", fill="both", expand=True, padx=(6, 0))
        tk.Label(rider_frame, text="Your Riders",
                 font=("Helvetica", 10, "bold"),
                 fg=STAGES_HL, bg=CARD_BG).pack(anchor="w", pady=(0, 6))
        self._race_rider_panel = tk.Frame(rider_frame, bg=CARD_BG)
        self._race_rider_panel.pack(fill="both", expand=True)
        self._race_rw = []

        self._race_results_frame = tk.Frame(inner, bg=CARD_BG, padx=15, pady=12)

        self._draw_race_profile(TourDeFrance.all_stages()[0])

    def _selected_race_stage(self):
        txt = self._race_stage_var.get()
        try:
            num = int(txt.split(":")[0].replace("Stage ", ""))
        except (ValueError, IndexError):
            num = 1
        return TourDeFrance.get_stage(num) or TourDeFrance.all_stages()[0]

    def _draw_race_profile(self, stage, leader_km=0.0):
        cv = self._race_cv
        cv.delete("all")
        W, H = self._RACE_PROF_W, self._RACE_PROF_H
        ML, MR, MT, MB = self._RACE_ML, self._RACE_MR, self._RACE_MT, self._RACE_MB
        dw = W - ML - MR
        dh = H - MT - MB
        self._race_draw_w = dw
        self._race_stage_cache = stage

        profile  = stage["height_profile"]
        total_km = stage["distance_km"]
        if len(profile) < 2:
            return

        elevs     = [e for _, e in profile]
        min_e     = min(elevs)
        max_e     = max(elevs)
        elev_range = max(max_e - min_e, 1)

        def to_x(km):
            return ML + int((km / total_km) * dw)
        def to_y(elev):
            return MT + dh - int(((elev - min_e) / elev_range) * dh)

        poly = [(to_x(0), H - MB)]
        for km, el in profile:
            poly.append((to_x(km), to_y(el)))
        poly.append((to_x(total_km), H - MB))
        cv.create_polygon([c for pt in poly for c in pt],
                          fill="#1e4060", outline="")

        line_pts = []
        for km, el in profile:
            line_pts.extend([to_x(km), to_y(el)])
        cv.create_line(line_pts, fill=STAGES_HL, width=2, smooth=True)

        for pct in (0, 0.25, 0.5, 0.75, 1.0):
            ev = int(min_e + pct * elev_range)
            yp = to_y(ev)
            cv.create_line(ML - 4, yp, ML, yp, fill=TEXT_DIM)
            cv.create_text(ML - 6, yp, text=f"{ev}m",
                           font=("Arial", 7), fill=TEXT_DIM, anchor="e")
            kv = total_km * pct
            xp = to_x(kv)
            cv.create_line(xp, H - MB, xp, H - MB + 4, fill=TEXT_DIM)
            cv.create_text(xp, H - MB + 10, text=f"{kv:.0f}km",
                           font=("Arial", 7), fill=TEXT_DIM, anchor="n")

        for sp in stage.get("sprint_points", []):
            xp = to_x(sp["km"])
            cv.create_line(xp, MT, xp, H - MB,
                           fill=GOLD, width=1, dash=(4, 3))
            cv.create_text(xp, MT + 2, text="⚡",
                           font=("Arial", 9), fill=GOLD, anchor="n")

        for cl in stage.get("mountain_bonus", []):
            xc = to_x(cl["km"])
            yc = to_y(cl["elevation_m"])
            col = CAT_COLORS.get(cl["cat"], "#ffffff")
            sz = 7
            cv.create_polygon(xc, yc - sz * 2, xc - sz, yc, xc + sz, yc,
                              fill=col, outline="white", width=1)
            cv.create_text(xc, yc - sz * 2 - 6, text=cl["cat"],
                           font=("Arial", 7, "bold"), fill=col, anchor="s")

        mx = to_x(leader_km)
        self._race_marker = cv.create_line(
            mx, MT, mx, H - MB, fill=ACCENT, width=2, dash=(6, 3))
        self._race_marker_label = cv.create_text(
            mx, MT - 2, text=f"{leader_km:.1f} km",
            font=("Arial", 7, "bold"), fill=ACCENT, anchor="s")

    def _update_race_marker(self, leader_km):
        cv = self._race_cv
        stage = self._race_stage_cache
        x = self._RACE_ML + int(
            (leader_km / stage["distance_km"]) * self._race_draw_w)
        cv.coords(self._race_marker,
                  x, self._RACE_MT, x, self._RACE_PROF_H - self._RACE_MB)
        cv.coords(self._race_marker_label, x, self._RACE_MT - 2)
        cv.itemconfigure(self._race_marker_label,
                         text=f"{leader_km:.1f} km")

    def _build_race_rider_widgets(self):
        for w in self._race_rider_panel.winfo_children():
            w.destroy()
        self._race_rw = []
        if self.race_sim is None:
            return
        for i, agent in enumerate(self.race_sim.agents):
            bg = ROW_ALT_A if i % 2 == 0 else ROW_ALT_B
            row = tk.Frame(self._race_rider_panel, bg=bg)
            row.pack(fill="x", pady=1)

            tk.Label(row, text=agent["name"],
                     font=("Helvetica", 9, "bold"), fg=TEXT_LIGHT,
                     bg=bg, width=20, anchor="w").pack(
                side="left", padx=(4, 2), pady=3)

            task_short = {"Protected Leader": "LDR",
                          "Domestique": "DOM",
                          "Breakaway Hunter": "BRK",
                          "Sprint Specialist": "SPR",
                          "Mountain Support": "MTN"}.get(
                agent["task"], agent["task"][:3].upper())
            tk.Label(row, text=task_short,
                     font=("Helvetica", 7, "bold"), fg=TACTICS_HL,
                     bg=bg, width=4).pack(side="left", padx=(0, 4))

            bar_w, bar_h = 90, 12
            bar_cv = tk.Canvas(row, width=bar_w, height=bar_h,
                               bg=bg, highlightthickness=0)
            bar_cv.pack(side="left", padx=(2, 4), pady=3)

            e_var = tk.StringVar(value="100%")
            tk.Label(row, textvariable=e_var,
                     font=("Helvetica", 8), fg=PROGRESS_GOOD,
                     bg=bg, width=5).pack(side="left")

            s_var = tk.StringVar(value="0 km/h")
            tk.Label(row, textvariable=s_var,
                     font=("Helvetica", 8), fg=TEXT_DIM,
                     bg=bg, width=9, anchor="e").pack(side="left")

            km_var = tk.StringVar(value="0.0 km")
            tk.Label(row, textvariable=km_var,
                     font=("Helvetica", 8), fg=STAGES_HL,
                     bg=bg, width=9, anchor="e").pack(side="left", padx=(4, 4))

            self._race_rw.append({
                "bar_cv": bar_cv, "bar_w": bar_w, "bar_h": bar_h,
                "e_var": e_var, "s_var": s_var, "km_var": km_var,
                "bg": bg, "idx": i,
            })

    def _start_race(self):
        valid = [t for t in self.race_tactics if t.get("rider") is not None]
        if not valid:
            messagebox.showwarning(
                "No Riders Selected",
                "Please set up your race lineup in the Race Tactics tab first.")
            return

        stage = self._selected_race_stage()
        self.race_sim = RaceSimulation(stage, valid)
        self.race_sim.running = True

        self._race_results_frame.pack_forget()
        for w in self._race_results_frame.winfo_children():
            w.destroy()

        self._build_race_rider_widgets()
        self._draw_race_profile(stage, 0.0)

        self._race_start_btn.configure(state="disabled")
        self._race_status_var.set("Racing…")
        self._race_time_var.set("0:00:00")
        self._tick_race()

    def _tick_race(self):
        sim = self.race_sim
        if sim is None or not sim.running:
            return
        sim.step()
        self._redraw_race()
        if sim.finished:
            self._finish_race()
        else:
            self._race_after_id = self.root.after(
                RaceSimulation.TICK_MS, self._tick_race)

    def _redraw_race(self):
        sim = self.race_sim
        if sim is None:
            return
        self._race_time_var.set(RaceSimulation.fmt_time(sim.elapsed))
        if sim.is_tt:
            started = sum(1 for a in sim.agents if a["started"])
            finished = sum(1 for a in sim.agents if a["done"])
            self._race_status_var.set(
                f"TT – {started} on road, {finished} finished")

        self._update_race_marker(sim.leader_km())
        self._update_race_groups()
        self._update_race_riders()

    def _update_race_groups(self):
        sim = self.race_sim
        txt = self._race_grp_text
        txt.configure(state="normal")
        txt.delete("1.0", tk.END)

        if sim.is_tt:
            self._update_race_groups_tt(txt)
        else:
            self._update_race_groups_road(txt)

        txt.configure(state="disabled")

    def _update_race_groups_road(self, txt):
        sim = self.race_sim
        grps = sim.groups()
        if not grps:
            return

        leader_spd = grps[0][0]["speed"] if grps else 30.0
        leader_km  = grps[0][0]["km"]    if grps else 0.0

        for gi, grp in enumerate(grps):
            if gi == 0:
                txt.insert(tk.END, "═══ Leader Group ═══\n", "leader")
            else:
                gap_km = leader_km - grp[0]["km"]
                gap_s  = (gap_km / leader_spd * 3600) if leader_spd > 0 else 0
                txt.insert(tk.END,
                           f"\n      +{RaceSimulation.fmt_time(gap_s)} gap\n\n",
                           "gap")
                txt.insert(tk.END, f"═══ Group {gi + 1} ═══\n", "name")

            for a in grp:
                star = "★" if a["task"] == LEADER_TASK else "○"
                if a["done"]:
                    info = "✓ finished"
                else:
                    info = f'{a["speed"]:.1f} km/h  {a["energy"]:.0f}%'
                txt.insert(tk.END,
                           f"  {star} {a['name']:24s} {info}\n", "name")

    def _update_race_groups_tt(self, txt):
        sim = self.race_sim
        standings = sim.groups()  # returns flat list of (race_time, agent)
        if not standings:
            return

        txt.insert(tk.END, "═══ TIME TRIAL STANDINGS ═══\n\n", "leader")

        # Column header
        txt.insert(tk.END,
                   f"  {'Pos':>3}  {'Rider':24s} {'Race Time':>10} "
                   f"{'Gap':>10}  {'km':>7}  {'km/h':>6}  {'E%':>4}  {'Status':>10}\n",
                   "dim")
        txt.insert(tk.END, "  " + "─" * 90 + "\n", "dim")

        best_time = None
        for rank, (race_time, a) in enumerate(standings, 1):
            if a["done"] and best_time is None:
                best_time = a["race_time"]

            star = "★" if a["task"] == LEADER_TASK else " "

            if a["done"]:
                time_str = RaceSimulation.fmt_time(a["race_time"])
                if best_time is not None and a["race_time"] > best_time + 0.5:
                    gap_str = f'+{RaceSimulation.fmt_time(a["race_time"] - best_time)}'
                else:
                    gap_str = "—"
                status = "✓ Finished"
                avg_spd = (sim.total_km / (a["race_time"] / 3600.0)
                           ) if a["race_time"] > 0 else 0
            elif a["started"]:
                current_race_time = sim.elapsed - a["start_time"]
                time_str = RaceSimulation.fmt_time(current_race_time)
                gap_str = "on road"
                status = "🚴 Racing"
                avg_spd = a["speed"]
            else:
                time_str = "—"
                gap_str = ""
                status = f"⏳ Start {RaceSimulation.fmt_time(a['start_time'])}"
                avg_spd = 0

            # Colour tag based on position
            tag = "leader" if rank <= 3 else "name"

            txt.insert(tk.END,
                       f" {star}{rank:>3}.  {a['name']:24s} {time_str:>10} "
                       f"{gap_str:>10}  {a['km']:>6.1f}  {avg_spd:>5.1f}  "
                       f"{a['energy']:>3.0f}%  {status:>10}\n",
                       tag)

        # Summary at bottom
        started = sum(1 for a in sim.agents if a["started"])
        finished = sum(1 for a in sim.agents if a["done"])
        waiting = len(sim.agents) - started
        txt.insert(tk.END, f"\n  Started: {started}  |  "
                           f"Finished: {finished}  |  "
                           f"Waiting: {waiting}\n", "dim")

    def _update_race_riders(self):
        sim = self.race_sim
        if sim is None:
            return
        for w in self._race_rw:
            agent = sim.agents[w["idx"]]
            en = agent["energy"]
            cv = w["bar_cv"]
            bw, bh = w["bar_w"], w["bar_h"]
            cv.delete("all")
            cv.create_rectangle(0, 0, bw, bh, fill=DIM_WHEEL, outline="")
            fill_w = int((en / 100.0) * bw)
            if en > 60:
                col = PROGRESS_GOOD
            elif en > 30:
                col = PROGRESS_NEUTRAL
            else:
                col = MARKET_ON
            cv.create_rectangle(0, 0, fill_w, bh, fill=col, outline="")

            w["e_var"].set(f"{en:.0f}%")
            if sim.is_tt and not agent["started"]:
                w["s_var"].set("waiting")
                w["km_var"].set(f"T-{RaceSimulation.fmt_time(agent['start_time'] - sim.elapsed)}"
                                if agent["start_time"] > sim.elapsed else "starting")
            else:
                w["s_var"].set(f"{agent['speed']:.1f} km/h")
                w["km_var"].set(f"{agent['km']:.1f} km")

            elbl = cv.master.winfo_children()[3]
            elbl.configure(fg=col)

    def _finish_race(self):
        sim = self.race_sim
        sim.running = False
        self._race_status_var.set("🏁 Finished!")
        self._race_start_btn.configure(state="normal")

        # Award sponsor bonuses for player's riders
        done, dnf = sim.results()
        player_names = set(
            f'{r["first_name"]} {r["last_name"]}' for r in self.riders)
        for i, a in enumerate(done):
            position = i + 1
            if a["name"] in player_names:
                self._process_race_result_bonus(position, a["name"])

        self._update_top_bar_stats()
        self._show_race_results()

    def _show_race_results(self):
        rf = self._race_results_frame
        for w in rf.winfo_children():
            w.destroy()
        rf.pack(fill="x", padx=12, pady=(8, 20))

        tk.Label(rf, text="🏆  Race Results",
                 font=("Helvetica", 14, "bold"),
                 fg=GOLD, bg=CARD_BG).pack(anchor="w", pady=(0, 8))

        done, dnf = self.race_sim.results()
        if not done:
            tk.Label(rf, text="No finishers.",
                     font=("Helvetica", 11), fg=TEXT_DIM,
                     bg=CARD_BG).pack(anchor="w")
            return

        if self.race_sim.is_tt:
            winner_t = done[0]["race_time"]
        else:
            winner_t = done[0]["finish_time"]

        hdr = tk.Frame(rf, bg=BORDER)
        hdr.pack(fill="x", pady=(0, 2))
        for txt, w in [("Pos", 5), ("Rider", 26), ("Time", 12),
                       ("Gap", 12), ("Avg km/h", 10), ("Energy", 7)]:
            tk.Label(hdr, text=txt, font=("Helvetica", 9, "bold"),
                     fg=TEXT_LIGHT, bg=BORDER, width=w,
                     anchor="w").pack(side="left", padx=4, pady=4)

        canvas_wrap = tk.Frame(rf, bg=CARD_BG)
        canvas_wrap.pack(fill="x")
        res_canvas = tk.Canvas(canvas_wrap, bg=CARD_BG, highlightthickness=0)
        res_sb = ttk.Scrollbar(canvas_wrap, orient="vertical",
                               command=res_canvas.yview)
        res_inner = tk.Frame(res_canvas, bg=CARD_BG)
        res_inner.bind("<Configure>",
                       lambda e: res_canvas.configure(
                           scrollregion=res_canvas.bbox("all")))
        res_canvas.create_window((0, 0), window=res_inner, anchor="nw")
        res_canvas.configure(yscrollcommand=res_sb.set)
        res_canvas.pack(side="left", fill="both", expand=True)
        res_sb.pack(side="right", fill="y")
        res_canvas.configure(height=min(len(done) * 30 + 10, 320))

        podium_colors = {1: GOLD, 2: "#c0c0c0", 3: "#cd7f32"}
        for i, a in enumerate(done):
            rank = i + 1
            bg = ROW_ALT_A if i % 2 == 0 else ROW_ALT_B
            row = tk.Frame(res_inner, bg=bg)
            row.pack(fill="x", pady=1)

            if self.race_sim.is_tt:
                rider_time = a["race_time"]
            else:
                rider_time = a["finish_time"]
            gap_s = rider_time - winner_t
            gap_str = f"+{RaceSimulation.fmt_time(gap_s)}" if gap_s > 0.5 else "—"
            avg_spd = (self.race_sim.total_km /
                       (rider_time / 3600.0)) if rider_time > 0 else 0
            rc = podium_colors.get(rank, TEXT_LIGHT)

            tk.Label(row, text=f"{rank}",
                     font=("Helvetica", 10, "bold"), fg=rc,
                     bg=bg, width=5, anchor="w").pack(
                side="left", padx=4, pady=4)
            tk.Label(row, text=a["name"],
                     font=("Helvetica", 10), fg=TEXT_LIGHT,
                     bg=bg, width=26, anchor="w").pack(
                side="left", padx=4)
            tk.Label(row, text=RaceSimulation.fmt_time(rider_time),
                     font=("Helvetica", 10, "bold"), fg=STAGES_HL,
                     bg=bg, width=12, anchor="w").pack(
                side="left", padx=4)
            tk.Label(row, text=gap_str,
                     font=("Helvetica", 10),
                     fg=ACCENT if gap_s > 0.5 else TEXT_DIM,
                     bg=bg, width=12, anchor="w").pack(
                side="left", padx=4)
            tk.Label(row, text=f"{avg_spd:.1f}",
                     font=("Helvetica", 10), fg=TEXT_DIM,
                     bg=bg, width=10, anchor="w").pack(
                side="left", padx=4)
            tk.Label(row, text=f'{a["energy"]:.0f}%',
                     font=("Helvetica", 10), fg=PROGRESS_NEUTRAL,
                     bg=bg, width=7, anchor="w").pack(
                side="left", padx=4)

        if dnf:
            tk.Label(res_inner, text="DNF",
                     font=("Helvetica", 10, "bold"), fg=MARKET_ON,
                     bg=CARD_BG).pack(anchor="w", padx=8, pady=(8, 2))
            for a in dnf:
                tk.Label(res_inner,
                         text=f'  {a["name"]}  –  {a["km"]:.1f} km',
                         font=("Helvetica", 9), fg=TEXT_DIM,
                         bg=CARD_BG).pack(anchor="w", padx=8)
                
    # ══════════════════════════════════════════════════════════════════════════
    #  Stages Tab  (NEW)
    # ══════════════════════════════════════════════════════════════════════════

    # Colour helpers for stage type badges
    _STAGE_TYPE_COLORS = {
        STAGE_SPRINT:     "#53a8b6",
        STAGE_MOUNTAIN:   "#e94560",
        STAGE_TIME_TRIAL: "#f9a826",
        STAGE_HILLY:      "#81c784",
    }
    
    # ══════════════════════════════════════════════════════════════════════════
    #  Sponsors Tab
    # ══════════════════════════════════════════════════════════════════════════

    def _build_sponsors_tab(self, parent):
        inner = self._make_scroll_area(parent)

        hf = tk.Frame(inner, bg=CARD_BG, padx=20, pady=15)
        hf.pack(fill="x", padx=12, pady=(12, 8))
        ttk.Label(hf, text="💰  Sponsor Management",
                  style="SponsorHead.TLabel").pack(anchor="w")

        if self.current_sponsor:
            cur = SPONSORS[self.current_sponsor]
            cur_text = (f'Current sponsor: {cur["icon"]} {cur["name"]}  –  '
                        f'€{cur["weekly_payment"]:,}/week  |  '
                        f'Win: €{cur["win_bonus"]:,}  Podium: €{cur["podium_bonus"]:,}  '
                        f'Top-10: €{cur["top10_bonus"]:,}')
        else:
            cur_text = "No sponsor selected yet. Choose one below to start earning income."

        tk.Label(hf, text=cur_text,
                 font=("Helvetica", 10), fg=TEXT_DIM, bg=CARD_BG).pack(
            anchor="w", pady=(4, 0))

        if self.current_sponsor:
            tk.Label(hf,
                     text=f"⚠ Changing sponsor costs €{SPONSOR_SWITCH_COST:,}",
                     font=("Helvetica", 9, "italic"), fg=MARKET_ON,
                     bg=CARD_BG).pack(anchor="w", pady=(4, 0))

        grid = tk.Frame(inner, bg=APP_BG)
        grid.pack(fill="x", padx=12, pady=(12, 20))

        for idx, (key, sp) in enumerate(SPONSORS.items()):
            self._build_sponsor_card(grid, key, sp, idx)
            

    def _build_sponsor_card(self, parent, sp_key, sp, idx):
        is_current = (sp_key == self.current_sponsor)
        border_col = GOLD if is_current else BORDER

        card = tk.Frame(parent, bg=CARD_BG,
                        highlightbackground=border_col, highlightthickness=2)
        card.pack(fill="x", padx=10, pady=8)

        # Title bar
        title_bar = tk.Frame(card, bg=BORDER, padx=10, pady=8)
        title_bar.pack(fill="x")
        tk.Label(title_bar,
                 text=f'{sp["icon"]}  {sp["name"]}',
                 font=("Helvetica", 12, "bold"),
                 fg=GOLD if is_current else TEXT_LIGHT,
                 bg=BORDER).pack(side="left")
        if is_current:
            tk.Label(title_bar, text="  ★ ACTIVE",
                     font=("Helvetica", 10, "bold"),
                     fg=GOLD, bg=BORDER).pack(side="left", padx=(8, 0))

        # Body
        body = tk.Frame(card, bg=CARD_BG, padx=12, pady=10)
        body.pack(fill="x")

        tk.Label(body, text=sp["description"],
                 font=("Helvetica", 10), fg="#c4d4e0", bg=CARD_BG,
                 wraplength=900, justify="left").pack(anchor="w", pady=(0, 8))

        details = tk.Frame(body, bg=CARD_BG)
        details.pack(anchor="w", pady=(0, 8))

        for label, value, color in [
            ("Weekly Payment", f'€{sp["weekly_payment"]:,}', PROGRESS_GOOD),
            ("Win Bonus (1st)", f'€{sp["win_bonus"]:,}', GOLD),
            ("Podium Bonus (2nd-3rd)", f'€{sp["podium_bonus"]:,}', "#c0c0c0"),
            ("Top-10 Bonus (4th-10th)", f'€{sp["top10_bonus"]:,}', "#cd7f32"),
        ]:
            row = tk.Frame(details, bg=CARD_BG)
            row.pack(anchor="w", pady=1)
            tk.Label(row, text=f"  {label}:", font=("Helvetica", 9),
                     fg=TEXT_DIM, bg=CARD_BG, width=24,
                     anchor="w").pack(side="left")
            tk.Label(row, text=value, font=("Helvetica", 9, "bold"),
                     fg=color, bg=CARD_BG).pack(side="left")

        if not is_current:
            btn_text = "Select Sponsor" if not self.current_sponsor else f"Switch (€{SPONSOR_SWITCH_COST:,} fee)"
            ttk.Button(body, text=btn_text, style="Big.TButton",
                       command=lambda k=sp_key: self._select_sponsor(k)).pack(
                anchor="w", pady=(4, 0))

    def _select_sponsor(self, sp_key):
        sp = SPONSORS[sp_key]

        if self.current_sponsor:
            # Switching cost
            if self.budget < SPONSOR_SWITCH_COST:
                messagebox.showwarning(
                    "Insufficient Budget",
                    f"You need €{SPONSOR_SWITCH_COST:,} to switch sponsors.\n"
                    f"Current budget: €{self.budget:,}")
                return
            confirm = messagebox.askyesno(
                "Switch Sponsor",
                f'Switch to {sp["name"]}?\n\n'
                f'Switching fee: €{SPONSOR_SWITCH_COST:,}\n'
                f'New weekly income: €{sp["weekly_payment"]:,}/week')
            if not confirm:
                return
            self._record_transaction(
                "Sponsor Switch", -SPONSOR_SWITCH_COST,
                f'Switching from {SPONSORS[self.current_sponsor]["name"]} to {sp["name"]}')
        else:
            confirm = messagebox.askyesno(
                "Select Sponsor",
                f'Sign with {sp["name"]}?\n\n'
                f'Weekly income: €{sp["weekly_payment"]:,}/week')
            if not confirm:
                return

        self.current_sponsor = sp_key
        self._update_top_bar_stats()

        for w in self.content.winfo_children():
            w.destroy()
        self._build_sponsors_tab(self.content)
        
    # ══════════════════════════════════════════════════════════════════════════
    #  Finances Tab
    # ══════════════════════════════════════════════════════════════════════════

    def _build_finances_tab(self, parent):
        inner = self._make_scroll_area(parent)

        hf = tk.Frame(inner, bg=CARD_BG, padx=20, pady=15)
        hf.pack(fill="x", padx=12, pady=(12, 8))
        ttk.Label(hf, text="📊  Financial Overview",
                  style="FinanceHead.TLabel").pack(anchor="w")
        tk.Label(hf,
                 text=f"Current Budget: €{self.budget:,}  |  Week: {self.current_week}",
                 font=("Helvetica", 11, "bold"), fg=GOLD,
                 bg=CARD_BG).pack(anchor="w", pady=(4, 0))

        # Projected weekly summary
        proj = tk.Frame(inner, bg=CARD_BG, padx=15, pady=12)
        proj.pack(fill="x", padx=12, pady=(8, 4))
        tk.Label(proj, text="📋  Projected Weekly Balance",
                 font=("Helvetica", 11, "bold"), fg="#4fc3f7",
                 bg=CARD_BG).pack(anchor="w", pady=(0, 8))

        # Recurring income
        sponsor_weekly = 0
        if self.current_sponsor:
            sp = SPONSORS[self.current_sponsor]
            sponsor_weekly = sp["weekly_payment"]

        staff_weekly = sum(s["salary_weekly"] for s in self.staff.values())
        net_weekly = sponsor_weekly - staff_weekly

        proj_data = [
            ("Sponsor weekly payment",
             f'+€{sponsor_weekly:,}' if sponsor_weekly else "None",
             PROGRESS_GOOD if sponsor_weekly else TEXT_DIM),
            ("Staff salaries (total/week)",
             f'-€{staff_weekly:,}',
             MARKET_ON),
        ]

        # Add individual staff lines
        for role_key, member in self.staff.items():
            role = STAFF_ROLES[role_key]
            proj_data.append((
                f"   {role['icon']} {role['title']}: {member['first_name']} {member['last_name']}",
                f'-€{member["salary_weekly"]:,}/wk',
                TEXT_DIM,
            ))

        proj_data.append(("", "", TEXT_DIM))  # spacer
        net_color = PROGRESS_GOOD if net_weekly >= 0 else MARKET_ON
        proj_data.append((
            "Net weekly (fixed)",
            f'{"+" if net_weekly >= 0 else ""}€{net_weekly:,}',
            net_color,
        ))

        for label, value, color in proj_data:
            if label == "" and value == "":
                tk.Frame(proj, bg=BORDER, height=1).pack(fill="x", pady=4)
                continue
            row = tk.Frame(proj, bg=CARD_BG)
            row.pack(fill="x", pady=1)
            tk.Label(row, text=label, font=("Helvetica", 9),
                     fg=TEXT_DIM, bg=CARD_BG, width=50,
                     anchor="w").pack(side="left", padx=(8, 0))
            tk.Label(row, text=value, font=("Helvetica", 9, "bold"),
                     fg=color, bg=CARD_BG, width=16,
                     anchor="e").pack(side="left")

        # Advance week button
        btn_frame = tk.Frame(inner, bg=APP_BG)
        btn_frame.pack(fill="x", padx=12, pady=(8, 4))
        ttk.Button(btn_frame, text="⏩  Advance Week", style="Big.TButton",
                   command=self._ui_advance_week).pack(side="left", padx=8)
        tk.Label(btn_frame,
                 text="(Processes weekly sponsor income and staff salaries)",
                 font=("Helvetica", 9, "italic"), fg=TEXT_DIM,
                 bg=APP_BG).pack(side="left", padx=(8, 0))

        # Weekly transaction log
        log_frame = tk.Frame(inner, bg=CARD_BG, padx=15, pady=12)
        log_frame.pack(fill="x", padx=12, pady=(8, 20))
        tk.Label(log_frame, text="📒  Transaction History (by Week)",
                 font=("Helvetica", 11, "bold"), fg="#4fc3f7",
                 bg=CARD_BG).pack(anchor="w", pady=(0, 8))

        summary = self._get_weekly_summary()
        if not summary:
            tk.Label(log_frame,
                     text="No transactions recorded yet. Advance a week or complete a race.",
                     font=("Helvetica", 10, "italic"), fg=TEXT_DIM,
                     bg=CARD_BG).pack(anchor="w", padx=8, pady=8)
        else:
            # Table header
            hdr = tk.Frame(log_frame, bg=BORDER)
            hdr.pack(fill="x", pady=(0, 2))
            for txt, w in [("Week", 6), ("Category", 22), ("Description", 40),
                           ("Amount", 14)]:
                tk.Label(hdr, text=txt, font=("Helvetica", 9, "bold"),
                         fg=TEXT_LIGHT, bg=BORDER, width=w,
                         anchor="w").pack(side="left", padx=4, pady=4)

            for week_num in sorted(summary.keys(), reverse=True):
                ws = summary[week_num]
                # Week summary row
                net = ws["income"] - ws["expenses"]
                net_str = f'{"+" if net >= 0 else ""}€{net:,}'
                net_c = PROGRESS_GOOD if net >= 0 else MARKET_ON

                week_hdr = tk.Frame(log_frame, bg=BORDER)
                week_hdr.pack(fill="x", pady=(6, 1))
                tk.Label(week_hdr,
                         text=f"  Week {week_num}",
                         font=("Helvetica", 10, "bold"),
                         fg=STAGES_HL, bg=BORDER, width=8,
                         anchor="w").pack(side="left", padx=4, pady=3)
                tk.Label(week_hdr,
                         text=f'Income: +€{ws["income"]:,}',
                         font=("Helvetica", 9),
                         fg=PROGRESS_GOOD, bg=BORDER).pack(
                    side="left", padx=(12, 8), pady=3)
                tk.Label(week_hdr,
                         text=f'Expenses: -€{ws["expenses"]:,}',
                         font=("Helvetica", 9),
                         fg=MARKET_ON, bg=BORDER).pack(
                    side="left", padx=(0, 8), pady=3)
                tk.Label(week_hdr,
                         text=f'Net: {net_str}',
                         font=("Helvetica", 9, "bold"),
                         fg=net_c, bg=BORDER).pack(
                    side="left", padx=(0, 8), pady=3)

                # Individual items
                for i, item in enumerate(ws["items"]):
                    bg = ROW_ALT_A if i % 2 == 0 else ROW_ALT_B
                    irow = tk.Frame(log_frame, bg=bg)
                    irow.pack(fill="x", pady=0)

                    tk.Label(irow, text="", bg=bg,
                             width=6).pack(side="left", padx=4, pady=2)
                    tk.Label(irow, text=item["category"],
                             font=("Helvetica", 8), fg=TEXT_DIM,
                             bg=bg, width=22, anchor="w").pack(
                        side="left", padx=4, pady=2)
                    tk.Label(irow, text=item["description"],
                             font=("Helvetica", 8), fg=TEXT_LIGHT,
                             bg=bg, width=40, anchor="w").pack(
                        side="left", padx=4, pady=2)

                    amt = item["amount"]
                    amt_str = f'+€{amt:,}' if amt >= 0 else f'-€{abs(amt):,}'
                    amt_col = PROGRESS_GOOD if amt >= 0 else MARKET_ON
                    tk.Label(irow, text=amt_str,
                             font=("Helvetica", 8, "bold"),
                             fg=amt_col, bg=bg, width=14,
                             anchor="e").pack(side="left", padx=4, pady=2)

    def _ui_advance_week(self):
        self._advance_week()
        for w in self.content.winfo_children():
            w.destroy()
        self._build_finances_tab(self.content)

    def _build_stages_tab(self, parent):
        """
        Render all ten Tour de France stages as collapsible rows.
        Clicking a stage header toggles an expanded detail panel that shows
        the elevation profile canvas, climb categorisations, sprint points
        and classification point scales.
        """
        inner = self._make_scroll_area(parent)

        # Header banner
        hf = tk.Frame(inner, bg=CARD_BG, padx=20, pady=15)
        hf.pack(fill="x", padx=12, pady=(12,8))
        ttk.Label(hf, text="🏁  Tour de France – Stage Overview",
                  style="StagesHead.TLabel").pack(anchor="w")
        tk.Label(hf,
                 text=("Ten stages covering sprints, mountain finishes and a time trial. "
                       "Click any stage to expand full details and elevation profile."),
                 font=("Helvetica",10), fg=TEXT_DIM, bg=CARD_BG).pack(anchor="w", pady=(4,0))

        # Legend row
        leg = tk.Frame(inner, bg=APP_BG)
        leg.pack(fill="x", padx=20, pady=(0,8))
        for st, col in self._STAGE_TYPE_COLORS.items():
            tk.Label(leg, text="■", font=("Helvetica",12), fg=col,
                     bg=APP_BG).pack(side="left", padx=(0,2))
            tk.Label(leg, text=st, font=("Helvetica",9), fg=TEXT_DIM,
                     bg=APP_BG).pack(side="left", padx=(0,14))

        # One row per stage
        self._stage_detail_frames = {}
        for stage in TourDeFrance.all_stages():
            self._build_stage_row(inner, stage)

    def _build_stage_row(self, parent, stage):
        """Build a single collapsible stage row (header + hidden detail panel)."""
        num        = stage["number"]
        type_color = self._STAGE_TYPE_COLORS.get(stage["stage_type"], TEXT_DIM)
        row_bg     = ROW_ALT_A if num % 2 == 1 else ROW_ALT_B

        # ── Clickable header ──────────────────────────────────────────────────
        header = tk.Frame(parent, bg=row_bg,
                          highlightbackground=BORDER, highlightthickness=1)
        header.pack(fill="x", padx=12, pady=2)

        # Stage number badge
        badge = tk.Label(header,
                         text=f"  {num:02d}  ",
                         font=("Helvetica",13,"bold"),
                         fg=TEXT_LIGHT, bg=type_color,
                         padx=6, pady=8)
        badge.pack(side="left")

        # Departure → Arrival
        route_lbl = tk.Label(header,
                             text=f"  {stage['departure']}  →  {stage['arrival']}",
                             font=("Helvetica",11,"bold"),
                             fg=TEXT_LIGHT, bg=row_bg, pady=8)
        route_lbl.pack(side="left", padx=(6,0))

        # Stage type label
        tk.Label(header,
                 text=f"  [{stage['stage_type']}]",
                 font=("Helvetica",10,"italic"),
                 fg=type_color, bg=row_bg).pack(side="left", padx=(4,0))

        # Distance
        tk.Label(header,
                 text=f"{stage['distance_km']} km",
                 font=("Helvetica",10,"bold"),
                 fg=GOLD, bg=row_bg).pack(side="right", padx=16)

        # Climb & sprint count indicators
        if stage["climbs"]:
            tk.Label(header,
                     text=f"⛰ {len(stage['climbs'])} climb(s)",
                     font=("Helvetica",9), fg="#ff8800", bg=row_bg).pack(side="right", padx=8)
        if stage["sprint_points"]:
            tk.Label(header,
                     text=f"⚡ {len(stage['sprint_points'])} sprint(s)",
                     font=("Helvetica",9), fg=TACTICS_HL, bg=row_bg).pack(side="right", padx=8)

        # Toggle arrow label (updated on expand/collapse)
        arrow_var = tk.StringVar(value="▶")
        arrow_lbl = tk.Label(header, textvariable=arrow_var,
                              font=("Helvetica",10), fg=STAGES_HL, bg=row_bg, padx=8)
        arrow_lbl.pack(side="right")

        # ── Collapsible detail panel (hidden by default) ──────────────────────
        detail = tk.Frame(parent, bg=CARD_BG,
                          highlightbackground=BORDER, highlightthickness=1)
        # Do NOT pack yet – toggled on click
        self._stage_detail_frames[num] = {
            "frame": detail,
            "visible": False,
            "arrow": arrow_var,
            "built": False,   # lazy-build flag
            "stage": stage,
        }

        # Bind click to every widget in the header
        def _toggle(event, n=num):
            self._toggle_stage_detail(n)

        for widget in (header, badge, route_lbl, arrow_lbl):
            widget.bind("<Button-1>", _toggle)
            widget.configure(cursor="hand2")

    def _toggle_stage_detail(self, stage_num):
        """Show or hide the detail panel for the given stage number."""
        entry = self._stage_detail_frames[stage_num]
        frame = entry["frame"]

        if entry["visible"]:
            frame.pack_forget()
            entry["visible"] = False
            entry["arrow"].set("▶")
        else:
            # Lazy-build content on first open
            if not entry["built"]:
                self._build_stage_detail(frame, entry["stage"])
                entry["built"] = True
            # Insert detail immediately after the header
            frame.pack(fill="x", padx=12, pady=(0,4))
            entry["visible"] = True
            entry["arrow"].set("▼")

    def _build_stage_detail(self, parent, stage):
        """
        Populate the detail panel with:
          - narrative description
          - elevation profile canvas with climb and sprint markers
          - categorised climbs list with point scales
          - intermediate sprint list with point scale
        """
        pad = tk.Frame(parent, bg=CARD_BG)
        pad.pack(fill="x", padx=16, pady=12)

        # Description
        tk.Label(pad, text=stage["description"],
                 font=("Helvetica",10), fg="#c4d4e0", bg=CARD_BG,
                 wraplength=1100, justify="left").pack(anchor="w", pady=(0,12))

        # ── Elevation profile canvas ──────────────────────────────────────────
        PROF_W = 1100
        PROF_H = 160
        MARGIN_LEFT  = 50
        MARGIN_RIGHT = 20
        MARGIN_TOP   = 16
        MARGIN_BOT   = 30

        cv = tk.Canvas(pad, width=PROF_W, height=PROF_H,
                       bg="#0d1b2a", highlightthickness=1,
                       highlightbackground=BORDER)
        cv.pack(anchor="w", pady=(0,12))

        profile = stage["height_profile"]
        total_km = stage["distance_km"]

        if len(profile) >= 2:
            elev_vals = [e for _, e in profile]
            min_e = min(elev_vals)
            max_e = max(elev_vals)
            elev_range = max(max_e - min_e, 1)

            draw_w = PROF_W - MARGIN_LEFT - MARGIN_RIGHT
            draw_h = PROF_H - MARGIN_TOP  - MARGIN_BOT

            def to_x(km):
                return MARGIN_LEFT + int((km / total_km) * draw_w)

            def to_y(elev):
                norm = (elev - min_e) / elev_range
                return MARGIN_TOP + draw_h - int(norm * draw_h)

            # Build polygon points for filled silhouette
            poly_pts = [(to_x(0), PROF_H - MARGIN_BOT)]
            for km, elev in profile:
                poly_pts.append((to_x(km), to_y(elev)))
            poly_pts.append((to_x(total_km), PROF_H - MARGIN_BOT))

            flat = [coord for pt in poly_pts for coord in pt]
            cv.create_polygon(flat, fill="#1e4060", outline="")

            # Profile outline
            line_pts = []
            for km, elev in profile:
                line_pts.extend([to_x(km), to_y(elev)])
            cv.create_line(line_pts, fill=STAGES_HL, width=2, smooth=True)

            # Elevation axis labels
            for pct in (0, 0.25, 0.5, 0.75, 1.0):
                e_val = int(min_e + pct * elev_range)
                y_pos = to_y(e_val)
                cv.create_line(MARGIN_LEFT-4, y_pos, MARGIN_LEFT, y_pos,
                               fill=TEXT_DIM, width=1)
                cv.create_text(MARGIN_LEFT-6, y_pos,
                               text=f"{e_val}m", font=("Arial",7),
                               fill=TEXT_DIM, anchor="e")

            # Distance axis labels
            for pct in (0, 0.25, 0.5, 0.75, 1.0):
                km_val = total_km * pct
                x_pos  = to_x(km_val)
                base_y = PROF_H - MARGIN_BOT
                cv.create_line(x_pos, base_y, x_pos, base_y+4,
                               fill=TEXT_DIM, width=1)
                cv.create_text(x_pos, base_y+10,
                               text=f"{km_val:.0f}km",
                               font=("Arial",7), fill=TEXT_DIM, anchor="n")

            # Sprint markers – vertical yellow line + label
            for sp in stage["sprint_points"]:
                xp = to_x(sp["km"])
                cv.create_line(xp, MARGIN_TOP, xp, PROF_H - MARGIN_BOT,
                               fill=GOLD, width=1, dash=(4,3))
                cv.create_text(xp, MARGIN_TOP+2,
                               text="⚡", font=("Arial",9), fill=GOLD, anchor="n")

            # Mountain / climb markers – triangle + category label
            for cl in stage["mountain_bonus"]:
                xc = to_x(cl["km"])
                yc = to_y(cl["elevation_m"])
                col = CAT_COLORS.get(cl["cat"], "#ffffff")
                # Triangle marker
                size = 7
                cv.create_polygon(
                    xc, yc - size*2,
                    xc - size, yc,
                    xc + size, yc,
                    fill=col, outline="white", width=1
                )
                cv.create_text(xc, yc - size*2 - 6,
                               text=cl["cat"], font=("Arial",7,"bold"),
                               fill=col, anchor="s")

        # ── Climbs detail section ─────────────────────────────────────────────
        if stage["climbs"]:
            sec = tk.Frame(pad, bg=CARD_BG)
            sec.pack(anchor="w", fill="x", pady=(4,0))

            tk.Label(sec, text="⛰  Categorised Climbs",
                     font=("Helvetica",10,"bold"), fg="#ff8800",
                     bg=CARD_BG).pack(anchor="w", pady=(0,4))

            for cl in stage["climbs"]:
                col   = CAT_COLORS.get(cl["cat"], TEXT_DIM)
                pts   = MOUNTAIN_PTS.get(cl["cat"], [1])
                pts_str = "  ".join(f"P{i+1}:{p}pt" for i,p in enumerate(pts))

                row = tk.Frame(sec, bg=CARD_BG)
                row.pack(anchor="w", pady=1)

                tk.Label(row,
                         text=f"  {cl['cat']}",
                         font=("Helvetica",9,"bold"),
                         fg=col, bg=CARD_BG, width=7,
                         anchor="w").pack(side="left")
                tk.Label(row,
                         text=f"km {cl['km']:>5.1f}",
                         font=("Helvetica",9),
                         fg=TEXT_DIM, bg=CARD_BG, width=10,
                         anchor="w").pack(side="left")
                tk.Label(row,
                         text=f"{cl['elevation_m']} m",
                         font=("Helvetica",9,"bold"),
                         fg=STAGES_HL, bg=CARD_BG, width=8,
                         anchor="w").pack(side="left")
                tk.Label(row,
                         text=cl["name"],
                         font=("Helvetica",9,"italic"),
                         fg=TEXT_LIGHT, bg=CARD_BG, width=32,
                         anchor="w").pack(side="left")
                tk.Label(row,
                         text=f"Points: {pts_str}",
                         font=("Helvetica",8),
                         fg=GOLD, bg=CARD_BG).pack(side="left", padx=(8,0))

        # ── Sprint points detail section ──────────────────────────────────────
        if stage["sprint_points"]:
            sec2 = tk.Frame(pad, bg=CARD_BG)
            sec2.pack(anchor="w", fill="x", pady=(8,0))

            tk.Label(sec2, text="⚡  Intermediate Sprints",
                     font=("Helvetica",10,"bold"), fg=TACTICS_HL,
                     bg=CARD_BG).pack(anchor="w", pady=(0,4))

            pts_str = "  ".join(f"P{i+1}:{p}pt" for i,p in enumerate(SPRINT_PTS))
            for sp in stage["sprint_points"]:
                row2 = tk.Frame(sec2, bg=CARD_BG)
                row2.pack(anchor="w", pady=1)
                tk.Label(row2,
                         text=f"  km {sp['km']:>5.1f}",
                         font=("Helvetica",9),
                         fg=TEXT_DIM, bg=CARD_BG, width=12,
                         anchor="w").pack(side="left")
                tk.Label(row2,
                         text=sp["name"],
                         font=("Helvetica",9,"italic"),
                         fg=TEXT_LIGHT, bg=CARD_BG, width=36,
                         anchor="w").pack(side="left")
                tk.Label(row2,
                         text=f"Points: {pts_str}",
                         font=("Helvetica",8),
                         fg=GOLD, bg=CARD_BG).pack(side="left", padx=(8,0))

        # No climbs / no sprints notice
        if not stage["climbs"] and not stage["sprint_points"]:
            tk.Label(pad,
                     text="No categorised climbs or intermediate sprints on this stage.",
                     font=("Helvetica",10,"italic"), fg=TEXT_DIM, bg=CARD_BG).pack(anchor="w")



if __name__ == "__main__":
    root = tk.Tk()
    CyclingManagerApp(root)
    root.mainloop()