"""Round 2: household-office and play-celebration are split (Jonathan, 2026-12-20): sixteen subject-group values."""
import runpy
OLD = runpy.run_path("../stage2-round-1/groups.py")["GROUPS"]
GROUPS = {k: v for k, v in OLD.items() if k not in ("household-office", "play-celebration")}
GROUPS.update({
    "home": "an everyday thing in a house: furniture, beds, baths, toilets, cleaning and washing items, lamps, doors, windows, mirrors, wall clocks, candles.",
    "office": "paper and the things used with it: books, notebooks, pens and pencils, files, mail and envelopes, calendars, charts, labels, pins and clips.",
    "money": "coins, banknotes, payment cards and bags of money.",
    "sport": "the equipment of a sport or exercise: balls, nets, rackets, skis, skates, gloves, weights, fishing and archery gear.",
    "toy-game": "a toy, a game or a ride for play: dolls, teddy bears, playing cards, dice, puzzles, video games, kites, yo-yos, slides and carousels.",
    "award": "a prize: medals, trophies, ribbons and rosettes.",
    "party-festival": "for parties, festivals and ceremonies: balloons, fireworks, gifts, lanterns, decorations, tickets, a wedding.",
})
