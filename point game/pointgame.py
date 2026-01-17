import time
import os

# Game State - Starting with 10 points
points = 10.0
last_update = time.time()
ascension_multiplier = 1.0
boost_count = 0
ultrajump_count = 0
kangaroo_leap_count = 0
sky_elevator_count = 0
spacejump_count = 0

# Upgrade definitions: {name: [cost, points_per_second, owned_count]}
upgrades = {
    "1": {"name": "Clicker", "cost": 10, "pps": 0.5, "owned": 0},
    "2": {"name": "Generator", "cost": 50, "pps": 3, "owned": 0},
    "3": {"name": "Factory", "cost": 200, "pps": 15, "owned": 0},
    "4": {"name": "Mega Factory", "cost": 1000, "pps": 100, "owned": 0},
    "5": {"name": "Quantum Reactor", "cost": 5000, "pps": 600, "owned": 0},
    "6": {"name": "Antimatter Engine", "cost": 25000, "pps": 3500, "owned": 0},
    "7": {"name": "Black Hole Generator", "cost": 100000, "pps": 20000, "owned": 0},
    "8": {"name": "Universe Forge", "cost": 500000, "pps": 120000, "owned": 0},
    "9": {"name": "Multiverse Nexus", "cost": 2500000, "pps": 750000, "owned": 0},
    "10": {"name": "Reality Bender", "cost": 10000000, "pps": 5000000, "owned": 0},
    "11": {"name": "Dimension Splitter", "cost": 50000000, "pps": 30000000, "owned": 0},
    "12": {"name": "Infinity Engine", "cost": 250000000, "pps": 180000000, "owned": 0},
    "13": {"name": "Time Manipulator", "cost": 1000000000, "pps": 1000000000, "owned": 0},
    "14": {"name": "Cosmic Orchestrator", "cost": 5000000000, "pps": 6000000000, "owned": 0},
    "15": {"name": "Void Harvester", "cost": 25000000000, "pps": 35000000000, "owned": 0},
    "16": {"name": "Eternity Forge", "cost": 100000000000, "pps": 200000000000, "owned": 0},
    "17": {"name": "Omnipotence Core", "cost": 500000000000, "pps": 1200000000000, "owned": 0},
    "18": {"name": "Big Bang Machine", "cost": 2500000000000, "pps": 7000000000000, "owned": 0},
    "19": {"name": "Existence Engine", "cost": 10000000000000, "pps": 40000000000000, "owned": 0},
    "20": {"name": "The Singularity", "cost": 50000000000000, "pps": 250000000000000, "owned": 0},
    "21": {"name": "Probability Defier", "cost": 250000000000000, "pps": 1500000000000000, "owned": 0},
    "22": {"name": "Chaos Synthesizer", "cost": 1000000000000000, "pps": 8000000000000000, "owned": 0},
    "23": {"name": "Entropy Reverser", "cost": 5000000000000000, "pps": 45000000000000000, "owned": 0},
    "24": {"name": "Absolute Zero Reactor", "cost": 25000000000000000, "pps": 250000000000000000, "owned": 0},
    "25": {"name": "Infinite Recursion Loop", "cost": 100000000000000000, "pps": 1400000000000000000, "owned": 0},
    "26": {"name": "Hyperdimensional Matrix", "cost": 500000000000000000, "pps": 8000000000000000000, "owned": 0},
    "27": {"name": "Paradox Generator", "cost": 2500000000000000000, "pps": 45000000000000000000, "owned": 0},
    "28": {"name": "Meta-Universe Engine", "cost": 10000000000000000000, "pps": 250000000000000000000, "owned": 0},
    "29": {"name": "Transcendence Core", "cost": 50000000000000000000, "pps": 1400000000000000000000, "owned": 0},
    "30": {"name": "Omega Point", "cost": 250000000000000000000, "pps": 8000000000000000000000, "owned": 0},
    "31": {"name": "Divine Spark", "cost": 1000000000000000000000, "pps": 45000000000000000000000, "owned": 0},
    "32": {"name": "Akashic Records", "cost": 5000000000000000000000, "pps": 250000000000000000000000, "owned": 0},
    "33": {"name": "Prime Mover", "cost": 25000000000000000000000, "pps": 1400000000000000000000000, "owned": 0},
    "34": {"name": "Ultimate Answer", "cost": 100000000000000000000000, "pps": 8000000000000000000000000, "owned": 0},
    "35": {"name": "The Absolute", "cost": 500000000000000000000000, "pps": 50000000000000000000000000, "owned": 0},
    "36": {"name": "Nexus of All Things", "cost": 2500000000000000000000000, "pps": 300000000000000000000000000, "owned": 0},
    "37": {"name": "Eternal Recurrence", "cost": 10000000000000000000000000, "pps": 1700000000000000000000000000, "owned": 0},
    "38": {"name": "Cosmic Consciousness", "cost": 50000000000000000000000000, "pps": 10000000000000000000000000000, "owned": 0},
    "39": {"name": "Universal Mind", "cost": 250000000000000000000000000, "pps": 60000000000000000000000000000, "owned": 0},
    "40": {"name": "Infinite Potential", "cost": 1000000000000000000000000000, "pps": 350000000000000000000000000000, "owned": 0},
    "41": {"name": "Quantum Superposition", "cost": 5000000000000000000000000000, "pps": 2000000000000000000000000000000, "owned": 0},
    "42": {"name": "Multiversal Harmony", "cost": 25000000000000000000000000000, "pps": 12000000000000000000000000000000, "owned": 0},
    "43": {"name": "Source Code", "cost": 100000000000000000000000000000, "pps": 70000000000000000000000000000000, "owned": 0},
    "44": {"name": "Alpha and Omega", "cost": 500000000000000000000000000000, "pps": 400000000000000000000000000000000, "owned": 0},
    "45": {"name": "Universal Constant", "cost": 2500000000000000000000000000000, "pps": 2400000000000000000000000000000000, "owned": 0},
    "46": {"name": "Fundamental Force", "cost": 10000000000000000000000000000000, "pps": 14000000000000000000000000000000000, "owned": 0},
    "47": {"name": "Primordial Essence", "cost": 50000000000000000000000000000000, "pps": 85000000000000000000000000000000000, "owned": 0},
    "48": {"name": "Infinite Jest", "cost": 250000000000000000000000000000000, "pps": 500000000000000000000000000000000000, "owned": 0},
    "49": {"name": "Beyond Comprehension", "cost": 1000000000000000000000000000000000, "pps": 3000000000000000000000000000000000000, "owned": 0},
    "50": {"name": "The Unknowable", "cost": 5000000000000000000000000000000000, "pps": 18000000000000000000000000000000000000, "owned": 0},
    "51": {"name": "Eternal Flame", "cost": 25000000000000000000000000000000000, "pps": 110000000000000000000000000000000000000, "owned": 0},
    "52": {"name": "Cosmic Apex", "cost": 100000000000000000000000000000000000, "pps": 650000000000000000000000000000000000000, "owned": 0},
    "53": {"name": "Grand Unification", "cost": 500000000000000000000000000000000000, "pps": 4000000000000000000000000000000000000000, "owned": 0},
    "54": {"name": "Pure Energy", "cost": 2500000000000000000000000000000000000, "pps": 24000000000000000000000000000000000000000, "owned": 0},
    "55": {"name": "The Everything", "cost": 10000000000000000000000000000000000000, "pps": 150000000000000000000000000000000000000000, "owned": 0},
    "56": {"name": "Celestial Architect", "cost": 50000000000000000000000000000000000000, "pps": 900000000000000000000000000000000000000000, "owned": 0},
    "57": {"name": "Dimensional Weaver", "cost": 250000000000000000000000000000000000000, "pps": 5500000000000000000000000000000000000000000, "owned": 0},
    "58": {"name": "Infinity Incarnate", "cost": 1000000000000000000000000000000000000000, "pps": 33000000000000000000000000000000000000000000, "owned": 0},
    "59": {"name": "Cosmic Singularity", "cost": 5000000000000000000000000000000000000000, "pps": 200000000000000000000000000000000000000000000, "owned": 0},
    "60": {"name": "Temporal Sovereign", "cost": 25000000000000000000000000000000000000000, "pps": 1200000000000000000000000000000000000000000000, "owned": 0},
    "61": {"name": "Void Emperor", "cost": 100000000000000000000000000000000000000000, "pps": 7000000000000000000000000000000000000000000000, "owned": 0},
    "62": {"name": "Reality Architect", "cost": 500000000000000000000000000000000000000000, "pps": 42000000000000000000000000000000000000000000000, "owned": 0},
    "63": {"name": "Quantum Deity", "cost": 2500000000000000000000000000000000000000000, "pps": 260000000000000000000000000000000000000000000000, "owned": 0},
    "64": {"name": "Omniversal Core", "cost": 10000000000000000000000000000000000000000000, "pps": 1500000000000000000000000000000000000000000000000, "owned": 0},
    "65": {"name": "Eternal Witness", "cost": 50000000000000000000000000000000000000000000, "pps": 9000000000000000000000000000000000000000000000000, "owned": 0},
    "66": {"name": "Primordial Chaos", "cost": 250000000000000000000000000000000000000000000, "pps": 55000000000000000000000000000000000000000000000000, "owned": 0},
    "67": {"name": "Universal Consciousness", "cost": 1000000000000000000000000000000000000000000000, "pps": 330000000000000000000000000000000000000000000000000, "owned": 0},
    "68": {"name": "Infinite Recursion", "cost": 5000000000000000000000000000000000000000000000, "pps": 2000000000000000000000000000000000000000000000000000, "owned": 0},
    "69": {"name": "Cosmic Oversoul", "cost": 25000000000000000000000000000000000000000000000, "pps": 12000000000000000000000000000000000000000000000000000, "owned": 0},
    "70": {"name": "Boundless Entity", "cost": 100000000000000000000000000000000000000000000000, "pps": 70000000000000000000000000000000000000000000000000000, "owned": 0},
    "71": {"name": "Metaversal Nexus", "cost": 500000000000000000000000000000000000000000000000, "pps": 420000000000000000000000000000000000000000000000000000, "owned": 0},
    "72": {"name": "Dimensional Master", "cost": 2500000000000000000000000000000000000000000000000, "pps": 2600000000000000000000000000000000000000000000000000000, "owned": 0},
    "73": {"name": "Existence Weaver", "cost": 10000000000000000000000000000000000000000000000000, "pps": 15000000000000000000000000000000000000000000000000000000, "owned": 0},
    "74": {"name": "Absolute Infinity", "cost": 50000000000000000000000000000000000000000000000000, "pps": 90000000000000000000000000000000000000000000000000000000, "owned": 0},
    "75": {"name": "Supreme Architect", "cost": 250000000000000000000000000000000000000000000000000, "pps": 550000000000000000000000000000000000000000000000000000000, "owned": 0},
    "76": {"name": "Omniscient Mind", "cost": 1000000000000000000000000000000000000000000000000000, "pps": 3300000000000000000000000000000000000000000000000000000000, "owned": 0},
    "77": {"name": "Perfect Unity", "cost": 5000000000000000000000000000000000000000000000000000, "pps": 20000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "78": {"name": "Transcendent One", "cost": 25000000000000000000000000000000000000000000000000000, "pps": 120000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "79": {"name": "Ultimate Existence", "cost": 100000000000000000000000000000000000000000000000000000, "pps": 700000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "80": {"name": "The Infinite", "cost": 500000000000000000000000000000000000000000000000000000, "pps": 4500000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "81": {"name": "Eternal Matrix", "cost": 2500000000000000000000000000000000000000000000000000000, "pps": 27000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "82": {"name": "Dimensional Lord", "cost": 10000000000000000000000000000000000000000000000000000000, "pps": 160000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "83": {"name": "Cosmic Emperor", "cost": 50000000000000000000000000000000000000000000000000000000, "pps": 1000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "84": {"name": "Nexus Prime", "cost": 250000000000000000000000000000000000000000000000000000000, "pps": 6000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "85": {"name": "Infinity Weaver", "cost": 1000000000000000000000000000000000000000000000000000000000, "pps": 36000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "86": {"name": "Reality Engine", "cost": 5000000000000000000000000000000000000000000000000000000000, "pps": 220000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "87": {"name": "Void Sovereign", "cost": 25000000000000000000000000000000000000000000000000000000000, "pps": 1300000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "88": {"name": "Universal Forge", "cost": 100000000000000000000000000000000000000000000000000000000000, "pps": 8000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "89": {"name": "Quantum God", "cost": 500000000000000000000000000000000000000000000000000000000000, "pps": 48000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "90": {"name": "Eternity Core", "cost": 2500000000000000000000000000000000000000000000000000000000000, "pps": 290000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "91": {"name": "Supreme Unity", "cost": 10000000000000000000000000000000000000000000000000000000000000, "pps": 1700000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "92": {"name": "Omniversal Mind", "cost": 50000000000000000000000000000000000000000000000000000000000000, "pps": 10000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "93": {"name": "Celestial Throne", "cost": 250000000000000000000000000000000000000000000000000000000000000, "pps": 62000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "94": {"name": "Boundless Realm", "cost": 1000000000000000000000000000000000000000000000000000000000000000, "pps": 370000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "95": {"name": "Infinite Spiral", "cost": 5000000000000000000000000000000000000000000000000000000000000000, "pps": 2200000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "96": {"name": "Primordial Force", "cost": 25000000000000000000000000000000000000000000000000000000000000000, "pps": 13000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "97": {"name": "Cosmic Zenith", "cost": 100000000000000000000000000000000000000000000000000000000000000000, "pps": 80000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "98": {"name": "Absolute Power", "cost": 500000000000000000000000000000000000000000000000000000000000000000, "pps": 480000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "99": {"name": "Divine Nexus", "cost": 2500000000000000000000000000000000000000000000000000000000000000000, "pps": 2900000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "100": {"name": "Ultimate Reality", "cost": 10000000000000000000000000000000000000000000000000000000000000000000, "pps": 17000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "101": {"name": "Singularity Core", "cost": 50000000000000000000000000000000000000000000000000000000000000000000, "pps": 100000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "102": {"name": "Transcendent Sphere", "cost": 250000000000000000000000000000000000000000000000000000000000000000000, "pps": 620000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "103": {"name": "Eternal Flame", "cost": 1000000000000000000000000000000000000000000000000000000000000000000000, "pps": 3700000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "104": {"name": "Omnipresent Force", "cost": 5000000000000000000000000000000000000000000000000000000000000000000000, "pps": 22000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "105": {"name": "Cosmic Consciousness", "cost": 25000000000000000000000000000000000000000000000000000000000000000000000, "pps": 130000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "106": {"name": "Hyperdimensional Being", "cost": 100000000000000000000000000000000000000000000000000000000000000000000000, "pps": 800000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "107": {"name": "Multiversal Throne", "cost": 500000000000000000000000000000000000000000000000000000000000000000000000, "pps": 4800000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "108": {"name": "Infinite Observer", "cost": 2500000000000000000000000000000000000000000000000000000000000000000000000, "pps": 29000000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "109": {"name": "Reality Weaver", "cost": 10000000000000000000000000000000000000000000000000000000000000000000000000, "pps": 170000000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "110": {"name": "Omniscient Entity", "cost": 50000000000000000000000000000000000000000000000000000000000000000000000000, "pps": 1000000000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "111": {"name": "Supreme Oversoul", "cost": 250000000000000000000000000000000000000000000000000000000000000000000000000, "pps": 6200000000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "112": {"name": "Dimensional Apex", "cost": 1000000000000000000000000000000000000000000000000000000000000000000000000000, "pps": 37000000000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "113": {"name": "Eternal Sovereign", "cost": 5000000000000000000000000000000000000000000000000000000000000000000000000000, "pps": 220000000000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "114": {"name": "Cosmic Apotheosis", "cost": 25000000000000000000000000000000000000000000000000000000000000000000000000000, "pps": 1300000000000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "115": {"name": "Ultimate Transcendence", "cost": 100000000000000000000000000000000000000000000000000000000000000000000000000000, "pps": 8000000000000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "116": {"name": "Perfect Infinity", "cost": 500000000000000000000000000000000000000000000000000000000000000000000000000000, "pps": 48000000000000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "117": {"name": "Boundless Power", "cost": 2500000000000000000000000000000000000000000000000000000000000000000000000000000, "pps": 290000000000000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "118": {"name": "Absolute Existence", "cost": 10000000000000000000000000000000000000000000000000000000000000000000000000000000, "pps": 1700000000000000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "119": {"name": "The Eternal", "cost": 50000000000000000000000000000000000000000000000000000000000000000000000000000000, "pps": 10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "120": {"name": "Prime Creator", "cost": 250000000000000000000000000000000000000000000000000000000000000000000000000000000, "pps": 62000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "121": {"name": "Nexus of Creation", "cost": 1000000000000000000000000000000000000000000000000000000000000000000000000000000000, "pps": 370000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "122": {"name": "Supreme Architect", "cost": 5000000000000000000000000000000000000000000000000000000000000000000000000000000000, "pps": 2200000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "123": {"name": "Universal Constant", "cost": 25000000000000000000000000000000000000000000000000000000000000000000000000000000000, "pps": 13000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "124": {"name": "Divine Singularity", "cost": 100000000000000000000000000000000000000000000000000000000000000000000000000000000000, "pps": 80000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "125": {"name": "Omniversal Crown", "cost": 500000000000000000000000000000000000000000000000000000000000000000000000000000000000, "pps": 480000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "126": {"name": "Infinite Ascension", "cost": 2500000000000000000000000000000000000000000000000000000000000000000000000000000000000, "pps": 2900000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "127": {"name": "The Omnipotent", "cost": 10000000000000000000000000000000000000000000000000000000000000000000000000000000000000, "pps": 17000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "128": {"name": "Perfect Unity", "cost": 50000000000000000000000000000000000000000000000000000000000000000000000000000000000000, "pps": 100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "129": {"name": "The Alpha Omega", "cost": 250000000000000000000000000000000000000000000000000000000000000000000000000000000000000, "pps": 620000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0},
    "130": {"name": "Beyond All", "cost": 1000000000000000000000000000000000000000000000000000000000000000000000000000000000000000, "pps": 3700000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000, "owned": 0}
}

def calculate_pps():
    """Calculate total points per second from all owned upgrades"""
    total_pps = 0
    for upgrade in upgrades.values():
        total_pps += upgrade["owned"] * upgrade["pps"]
    return total_pps * ascension_multiplier

def format_multiplier(num):
    """Format multiplier with K/M/B/T/Qa/Qi notation"""
    if num >= 1e15:
        return f"{num / 1e15:.2f}Qi"
    elif num >= 1e12:
        return f"{num / 1e12:.2f}Qa"
    elif num >= 1e9:
        return f"{num / 1e9:.2f}B"
    elif num >= 1e6:
        return f"{num / 1e6:.2f}M"
    elif num >= 1000:
        return f"{num / 1000:.2f}K"
    else:
        return f"{num:.2f}"

def update_points():
    """Update points based on time elapsed"""
    global points, last_update
    current_time = time.time()
    time_elapsed = current_time - last_update
    pps = calculate_pps()
    points += pps * time_elapsed
    last_update = current_time

def display_game():
    """Display current game state"""
    update_points()
    
    print("\n" + "=" * 60)
    print("                    POINT GAME")
    print("=" * 60)
    print(f"\n*** CURRENT POINTS: {points:.2f} ***")
    print(f"*** Points per Second: {calculate_pps():.2f} ***")
    print(f"*** Ascension Multiplier: {format_multiplier(ascension_multiplier)}x ***")
    print(f"*** Total Boosts: {boost_count} ***")
    print(f"*** Ultrajumps: {ultrajump_count} ***")
    print(f"*** Kangaroo Leaps: {kangaroo_leap_count} ***")
    print(f"*** Sky Elevators: {sky_elevator_count} ***")
    print(f"*** Spacejumps: {spacejump_count} ***")
    if ultrajump_count > 0:
        boost_mode = ["DOUBLE", "TRIPLE", "QUADRUPLE", "QUINTUPLE", "SEXTUPLE", "SEPTUPLE", "OCTUPLE", "NONUPLE", "DECUPLE"]
        if ultrajump_count <= len(boost_mode):
            mode_name = boost_mode[ultrajump_count - 1]
        else:
            mode_name = f"{ultrajump_count + 1}X"
        print(f"*** {mode_name} BOOST MODE! ({ultrajump_count + 1}x Boosts per Boost) ***")
    if kangaroo_leap_count > 0:
        ultrajumps_per_activation = kangaroo_leap_count + 1
        print(f"*** KANGAROO LEAP ACTIVE! ({ultrajumps_per_activation} Ultrajumps per Ultrajump) ***")
    if sky_elevator_count > 0:
        kangaroos_per_activation = sky_elevator_count + 1
        print(f"*** SKY ELEVATOR ACTIVE! ({kangaroos_per_activation} Kangaroo Leaps per Kangaroo Leap) ***")
    if spacejump_count > 0:
        sky_elevators_per_activation = spacejump_count + 1
        print(f"*** SPACEJUMP ACTIVE! ({sky_elevators_per_activation} Sky Elevators per Sky Elevator) ***")
    
    # Check boost eligibility
    beyond_all_owned = upgrades["130"]["owned"]
    if beyond_all_owned >= 1:
        print(f"\n*** BOOST AVAILABLE! (Beyond All: {beyond_all_owned}) ***")
    if boost_count >= 5:
        print(f"\n*** ULTRAJUMP AVAILABLE! (Boosts: {boost_count}) ***")
    if boost_count >= 15:
        print(f"\n*** KANGAROO LEAP AVAILABLE! (Boosts: {boost_count}) ***")
    if boost_count >= 40:
        print(f"\n*** SKY ELEVATOR AVAILABLE! (Boosts: {boost_count}) ***")
    if boost_count >= 100:
        print(f"\n*** SPACEJUMP AVAILABLE! (Boosts: {boost_count}) ***")
    
    print("\n" + "=" * 60)
    print("                    UPGRADES")
    print("=" * 60)
    
    for key, upgrade in upgrades.items():
        owned_display = f"(Owned: {upgrade['owned']})" if upgrade['owned'] > 0 else ""
        print(f"\n[{key}] {upgrade['name']} {owned_display}")
        print(f"    Cost: {upgrade['cost']} points")
        print(f"    Generates: {upgrade['pps']} points/second")
    
    print("\n" + "=" * 60)
    if upgrades["130"]["owned"] >= 1:
        print("[B] BOOST (Double Multiplier & Reset)")
    if boost_count >= 5:
        print("[U] ULTRAJUMP (Cost: 3 Boosts, Triple Multiplier, +1 Boost Multiplier)")
    if boost_count >= 15:
        print("[K] KANGAROO LEAP (Cost: ALL Boosts & Ultrajumps, Quadruple Multiplier)")
    if boost_count >= 40:
        print("[S] SKY ELEVATOR (Cost: ALL Boosts/Kangaroos & 3 Ultrajumps, Quadruple Multiplier)")
    if boost_count >= 100:
        print("[J] SPACEJUMP (Cost: ALL Boosts/Ultrajumps/Kangaroos/Sky Elevators, Quintuple Multiplier)")
    print("[Q] Quit Game")
    print("=" * 60)

def purchase_upgrade(choice):
    """Purchase an upgrade if player has enough points"""
    global points
    
    if choice in upgrades:
        upgrade = upgrades[choice]
        if points >= upgrade["cost"]:
            points -= upgrade["cost"]
            upgrade["owned"] += 1
            print(f"\nPurchased {upgrade['name']}! Points remaining: {points:.2f}")
            time.sleep(1)
            return True
        else:
            print(f"\nNot enough points! Need {upgrade['cost']}, you have {points:.2f}")
            time.sleep(1.5)
            return False
    return False

def perform_ultrajump():
    """Activate ultrajump - costs 3 boosts, triples multiplier, increases boost multiplier"""
    global boost_count, ultrajump_count, ascension_multiplier
    
    # Check if eligible
    if boost_count < 5:
        print(f"\nCannot activate ultrajump! Need 5 boosts, you have {boost_count}")
        time.sleep(2)
        return False
    
    # Calculate ultrajumps to gain (based on kangaroo leap count)
    ultrajumps_to_gain = kangaroo_leap_count + 1
    
    # Show current and next boost mode
    boost_modes = ["DOUBLE", "TRIPLE", "QUADRUPLE", "QUINTUPLE", "SEXTUPLE", "SEPTUPLE", "OCTUPLE", "NONUPLE", "DECUPLE"]
    current_mode = boost_modes[ultrajump_count] if ultrajump_count < len(boost_modes) else f"{ultrajump_count + 1}X"
    next_level = ultrajump_count + ultrajumps_to_gain
    next_mode = boost_modes[next_level] if next_level < len(boost_modes) else f"{next_level + 1}X"
    
    # Confirm ultrajump
    print("\n" + "*" * 60)
    print("                ULTRAJUMP AVAILABLE!")
    print("*" * 60)
    print(f"\nUltrajump Level: {ultrajump_count} -> {ultrajump_count + ultrajumps_to_gain}")
    if kangaroo_leap_count > 0:
        print(f"KANGAROO LEAP ACTIVE: Gaining {ultrajumps_to_gain} ultrajumps!")
    print(f"Current Boosts: {boost_count}")
    print(f"Cost: 3 boosts (you'll have {boost_count - 3})")
    print(f"\nCurrent Multiplier: {format_multiplier(ascension_multiplier)}x")
    print(f"New Multiplier: {format_multiplier((ascension_multiplier / 8) * 3)}x")
    print(f"\nBoost Mode: {current_mode} -> {next_mode}")
    print(f"Future boosts will give {next_level + 1} boosts each!")
    print("\nPERMANENT EFFECTS:")
    print("  - Your multiplier will TRIPLE!")
    print(f"  - Boost multiplier increases to {next_level + 1}x!")
    confirm = input("\nActivate ULTRAJUMP? (yes/no): ").strip().lower()
    
    if confirm == "yes":
        # Remove 3 boosts and adjust multiplier
        boost_count -= 3
        ascension_multiplier /= (2 ** 3)  # Lose the multiplier from those 3 boosts
        
        # Triple the multiplier
        ascension_multiplier *= 3
        
        # Add ultrajumps (multiple if kangaroo leap active)
        ultrajump_count += ultrajumps_to_gain
        
        print(f"\n*** ULTRAJUMP ACTIVATED! +{ultrajumps_to_gain} Ultrajumps! ***")
        print(f"*** New multiplier: {format_multiplier(ascension_multiplier)}x ***")
        print(f"*** Boosts remaining: {boost_count} ***")
        print(f"*** Total ultrajumps: {ultrajump_count} ***")
        print(f"*** Future boosts will grant {ultrajump_count + 1} boosts each! ***")
        time.sleep(4)
        return True
    else:
        print("\nUltrajump cancelled.")
        time.sleep(1)
        return False

def perform_kangaroo_leap():
    """Activate kangaroo leap - removes all boosts & ultrajumps, quadruples multiplier, enables multiple ultrajumps per activation"""
    global boost_count, ultrajump_count, kangaroo_leap_count, ascension_multiplier
    
    # Check if eligible
    if boost_count < 15:
        print(f"\nCannot activate kangaroo leap! Need 15 boosts, you have {boost_count}")
        time.sleep(2)
        return False
    
    # Calculate kangaroo leaps to gain (based on sky elevator count)
    kangaroo_leaps_to_gain = sky_elevator_count + 1
    
    # Calculate new ultrajump multiplier
    new_ultrajump_multiplier = kangaroo_leap_count + kangaroo_leaps_to_gain + 1
    
    # Confirm kangaroo leap
    print("\n" + "*" * 60)
    print("              KANGAROO LEAP AVAILABLE!")
    print("*" * 60)
    print(f"\nKangaroo Leap Level: {kangaroo_leap_count} -> {kangaroo_leap_count + kangaroo_leaps_to_gain}")
    if sky_elevator_count > 0:
        print(f"SKY ELEVATOR ACTIVE: Gaining {kangaroo_leaps_to_gain} kangaroo leaps!")
    print(f"\nCurrent Boosts: {boost_count} (ALL will be removed)")
    print(f"Current Ultrajumps: {ultrajump_count} (ALL will be removed)")
    print(f"\nCurrent Multiplier: {format_multiplier(ascension_multiplier)}x")
    print(f"New Multiplier: {format_multiplier((ascension_multiplier / (2 ** boost_count)) * 4)}x")
    print(f"\nUltrajump Multiplier: {kangaroo_leap_count + 1}x -> {new_ultrajump_multiplier}x")
    print(f"Future ultrajumps will grant {new_ultrajump_multiplier} ultrajumps each!")
    print("\nPERMANENT EFFECTS:")
    print("  - Your multiplier will QUADRUPLE!")
    print("  - ALL boosts and ultrajumps will be REMOVED!")
    print(f"  - Each ultrajump activation will grant {new_ultrajump_multiplier} ultrajumps!")
    confirm = input("\nActivate KANGAROO LEAP? (yes/no): ").strip().lower()
    
    if confirm == "yes":
        # Remove all boosts and ultrajumps (and adjust multiplier for lost boosts)
        ascension_multiplier /= (2 ** boost_count)  # Lose the multiplier from all boosts
        boost_count = 0
        ultrajump_count = 0
        
        # Quadruple the multiplier
        ascension_multiplier *= 4
        
        # Add kangaroo leaps (multiple if sky elevator active)
        kangaroo_leap_count += kangaroo_leaps_to_gain
        
        print(f"\n*** KANGAROO LEAP ACTIVATED! +{kangaroo_leaps_to_gain} Kangaroo Leaps! ***")
        print(f"*** New multiplier: {format_multiplier(ascension_multiplier)}x ***")
        print(f"*** All boosts and ultrajumps removed! ***")
        print(f"*** Total kangaroo leaps: {kangaroo_leap_count} ***")
        print(f"*** Ultrajumps now grant {kangaroo_leap_count + 1} ultrajumps each! ***")
        time.sleep(4)
        return True
    else:
        print("\nKangaroo leap cancelled.")
        time.sleep(1)
        return False

def perform_sky_elevator():
    """Activate sky elevator - removes all boosts, kangaroo leaps, and 3 ultrajumps, quadruples multiplier, enables multiple kangaroo leaps per activation"""
    global boost_count, ultrajump_count, kangaroo_leap_count, sky_elevator_count, ascension_multiplier
    
    # Check if eligible
    if boost_count < 40:
        print(f"\nCannot activate sky elevator! Need 40 boosts, you have {boost_count}")
        time.sleep(2)
        return False
    
    if ultrajump_count < 3:
        print(f"\nCannot activate sky elevator! Need at least 3 ultrajumps, you have {ultrajump_count}")
        time.sleep(2)
        return False
    
    # Calculate sky elevators to gain (based on spacejump count)
    sky_elevators_to_gain = spacejump_count + 1
    
    # Calculate kangaroo leaps per activation
    new_kangaroo_multiplier = sky_elevator_count + sky_elevators_to_gain + 1
    
    # Confirm sky elevator
    print("\n" + "*" * 60)
    print("              SKY ELEVATOR AVAILABLE!")
    print("*" * 60)
    print(f"\nSky Elevator Level: {sky_elevator_count} -> {sky_elevator_count + sky_elevators_to_gain}")
    if spacejump_count > 0:
        print(f"SPACEJUMP ACTIVE: Gaining {sky_elevators_to_gain} sky elevators!")
    print(f"\nCurrent Boosts: {boost_count} (ALL will be removed)")
    print(f"Current Kangaroo Leaps: {kangaroo_leap_count} (ALL will be removed)")
    print(f"Current Ultrajumps: {ultrajump_count} (3 will be removed)")
    print(f"\nCurrent Multiplier: {format_multiplier(ascension_multiplier)}x")
    print(f"New Multiplier: {format_multiplier((ascension_multiplier / (2 ** boost_count)) * 4)}x")
    print(f"\nKangaroo Leap Multiplier: {sky_elevator_count + 1}x -> {new_kangaroo_multiplier}x")
    print(f"Future kangaroo leaps will grant {new_kangaroo_multiplier} kangaroo leaps each!")
    print("\nPERMANENT EFFECTS:")
    print("  - Your multiplier will QUADRUPLE!")
    print("  - ALL boosts and kangaroo leaps will be REMOVED!")
    print("  - 3 ultrajumps will be REMOVED!")
    print(f"  - Each kangaroo leap grants {new_kangaroo_multiplier} kangaroo leaps!")
    confirm = input("\nActivate SKY ELEVATOR? (yes/no): ").strip().lower()
    
    if confirm == "yes":
        # Remove all boosts and kangaroo leaps, remove 3 ultrajumps (and adjust multiplier for lost boosts)
        ascension_multiplier /= (2 ** boost_count)  # Lose the multiplier from all boosts
        boost_count = 0
        kangaroo_leap_count = 0
        ultrajump_count -= 3
        
        # Quadruple the multiplier
        ascension_multiplier *= 4
        
        # Add sky elevators (multiple if spacejump active)
        sky_elevators_to_gain = spacejump_count + 1
        sky_elevator_count += sky_elevators_to_gain
        
        print(f"\n*** SKY ELEVATOR ACTIVATED! +{sky_elevators_to_gain} Sky Elevators! ***")
        print(f"*** New multiplier: {format_multiplier(ascension_multiplier)}x ***")
        print(f"*** Boosts and kangaroo leaps removed! ***")
        print(f"*** Ultrajumps remaining: {ultrajump_count} ***")
        print(f"*** Total sky elevators: {sky_elevator_count} ***")
        print(f"*** Kangaroo leaps now grant {sky_elevator_count + 1} kangaroo leaps each! ***")
        time.sleep(4)
        return True
    else:
        print("\nSky elevator cancelled.")
        time.sleep(1)
        return False

def perform_spacejump():
    """Activate spacejump - removes all boosts, ultrajumps, kangaroo leaps, and sky elevators, quintuples multiplier, enables multiple sky elevators per activation"""
    global boost_count, ultrajump_count, kangaroo_leap_count, sky_elevator_count, spacejump_count, ascension_multiplier
    
    # Check if eligible
    if boost_count < 100:
        print(f"\nCannot activate spacejump! Need 100 boosts, you have {boost_count}")
        time.sleep(2)
        return False
    
    # Calculate new sky elevator multiplier
    new_sky_elevator_multiplier = spacejump_count + 2
    
    # Confirm spacejump
    print("\n" + "*" * 60)
    print("              SPACEJUMP AVAILABLE!")
    print("*" * 60)
    print(f"\nSpacejump Level: {spacejump_count} -> {spacejump_count + 1}")
    print(f"\nCurrent Boosts: {boost_count} (ALL will be removed)")
    print(f"Current Ultrajumps: {ultrajump_count} (ALL will be removed)")
    print(f"Current Kangaroo Leaps: {kangaroo_leap_count} (ALL will be removed)")
    print(f"Current Sky Elevators: {sky_elevator_count} (ALL will be removed)")
    print(f"\nCurrent Multiplier: {format_multiplier(ascension_multiplier)}x")
    print(f"New Multiplier: {format_multiplier((ascension_multiplier / (2 ** boost_count)) * 5)}x")
    print(f"\nSky Elevator Multiplier: {spacejump_count + 1}x -> {new_sky_elevator_multiplier}x")
    print(f"Future sky elevators will grant {new_sky_elevator_multiplier} sky elevators each!")
    print("\nPERMANENT EFFECTS:")
    print("  - Your multiplier will QUINTUPLE!")
    print("  - ALL boosts, ultrajumps, kangaroo leaps, and sky elevators will be REMOVED!")
    print(f"  - Each sky elevator activation will grant {new_sky_elevator_multiplier} sky elevators!")
    confirm = input("\nActivate SPACEJUMP? (yes/no): ").strip().lower()
    
    if confirm == "yes":
        # Remove all boosts, ultrajumps, kangaroo leaps, and sky elevators (and adjust multiplier for lost boosts)
        ascension_multiplier /= (2 ** boost_count)  # Lose the multiplier from all boosts
        boost_count = 0
        ultrajump_count = 0
        kangaroo_leap_count = 0
        sky_elevator_count = 0
        
        # Quintuple the multiplier
        ascension_multiplier *= 5
        
        # Add spacejump
        spacejump_count += 1
        
        print(f"\n*** SPACEJUMP {spacejump_count} ACTIVATED! ***")
        print(f"*** New multiplier: {format_multiplier(ascension_multiplier)}x ***")
        print(f"*** All boosts, ultrajumps, kangaroo leaps, and sky elevators removed! ***")
        print(f"*** Total spacejumps: {spacejump_count} ***")
        print(f"*** Sky elevators now grant {spacejump_count + 1} sky elevators each! ***")
        time.sleep(4)
        return True
    else:
        print("\nSpacejump cancelled.")
        time.sleep(1)
        return False

def perform_boost():
    """Perform boost/ascension - reset progress but double multiplier"""
    global points, last_update, ascension_multiplier, boost_count
    
    # Check if eligible
    if upgrades["130"]["owned"] < 1:
        print(f"\nCannot boost! Need 1 Beyond All upgrade, you have {upgrades['130']['owned']}")
        time.sleep(2)
        return False
    
    # Determine boost amount based on ultrajump count
    boosts_to_add = ultrajump_count + 1
    
    # Confirm boost
    print("\n" + "*" * 60)
    print("                  BOOST AVAILABLE!")
    print("*" * 60)
    print(f"\nCurrent Multiplier: {format_multiplier(ascension_multiplier)}x")
    print(f"New Multiplier: {format_multiplier(ascension_multiplier * (2 ** boosts_to_add))}x")
    if ultrajump_count > 0:
        print(f"\nBOOST MODE ACTIVE: You will gain {boosts_to_add} boosts!")
    print("\nThis will reset your points and upgrades!")
    print("But your multiplier will DOUBLE permanently!")
    confirm = input("\nAre you sure you want to BOOST? (yes/no): ").strip().lower()
    
    if confirm == "yes":
        # Add boosts (each boost doubles the multiplier)
        boost_count += boosts_to_add
        ascension_multiplier *= (2 ** boosts_to_add)
        
        # Reset points
        points = 10.0
        last_update = time.time()
        
        # Reset all upgrades
        for upgrade in upgrades.values():
            upgrade["owned"] = 0
        
        print(f"\n*** BOOST COMPLETE! New multiplier: {format_multiplier(ascension_multiplier)}x ***")
        print(f"*** Boosts gained: {boosts_to_add} | Total boosts: {boost_count} ***")
        time.sleep(3)
        return True
    else:
        print("\nBoost cancelled.")
        time.sleep(1)
        return False

def main():
    """Main game loop"""
    print("\n" + "*" * 60)
    print("Welcome to Point Game!")
    print(f"You are starting with {points} points!")
    print("*" * 60)
    time.sleep(2)
    
    while True:
        display_game()
        update_points()
        choice = input(f"\n>>> YOU HAVE {points:.2f} POINTS <<< What would you like to buy? (or Q to quit, B to boost, U for ultrajump, K for kangaroo leap, S for sky elevator, J for spacejump): ").strip()
        
        if choice.lower() == 'q':
            print("\nThanks for playing Point Game!")
            break
        elif choice.lower() == 'b':
            perform_boost()
        elif choice.lower() == 'u':
            perform_ultrajump()
        elif choice.lower() == 'k':
            perform_kangaroo_leap()
        elif choice.lower() == 's':
            perform_sky_elevator()
        elif choice.lower() == 'j':
            perform_spacejump()
        elif choice in upgrades:
            purchase_upgrade(choice)
        else:
            print("\nInvalid choice!")
            time.sleep(1)

if __name__ == "__main__":
    main()
