"""Round 2: replace the household-office and play-celebration entries with seven, update the counts and the references."""
import re, csv, collections
from pathlib import Path
G = Path("../../glossary.md"); t = G.read_text()
cnt = collections.Counter(r["subject_group"] for r in csv.DictReader(open("../../concepts.csv")))
EX = "https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json"
H = "2026-12-20 added (stage 2, round 2: `household-office` split into `home`, `office` and `money`; `play-celebration` into `sport`, `toy-game`, `award` and `party-festival`, Jonathan's request)."
NEW = [
 ("home","home","Home is a subject group of concepts that are everyday things of a house.","Includes furniture, beds, baths, toilets, cleaning and washing items, lamps, doors, windows, mirrors, wall clocks, candles and umbrellas. Excludes paper and stationery (`office`), money (`money`) and a tool or device (`tool-device`).","sofa","A pencil: it is an `office` thing."),
 ("office","office","Office is a subject group of concepts that are paper and the things used with it.","Includes books, notebooks, pens and pencils, files, mail, envelopes, calendars, charts, labels, pins and clips. Excludes a laptop or phone (`tool-device`) and money (`money`).","closed book","A sofa: it is a `home` thing."),
 ("money","money","Money is a subject group of concepts that are used to pay.","Includes coins, banknotes, payment cards and bags of money. Excludes the building where it is kept (`place`).","euro banknote","A bank: it is a `place`."),
 ("sport","sport","Sport is a subject group of concepts that are the equipment of a sport or of exercise.","Includes balls, nets, rackets, skis, skates, gloves, weights and fishing and archery gear. Excludes a prize won at a sport (`award`) and a toy ball for play (`toy-game`).","soccer ball","A trophy: it is an `award`."),
 ("toy-game","toy game","A toy game is a subject group of concepts that are toys, games or rides for play.","Includes dolls, teddy bears, playing cards, dice, puzzles, video games, kites, yo-yos, slides and carousels. Excludes the equipment of a sport (`sport`) and party items (`party-festival`).","teddy bear","A football: it is `sport` equipment."),
 ("award","award","An award is a subject group of concepts that are prizes.","Includes medals, trophies, ribbons and rosettes. Excludes the sport or contest itself (`sport`).","trophy","A football: it is `sport` equipment."),
 ("party-festival","party festival","A party festival is a subject group of concepts that belong to parties, festivals and ceremonies.","Includes balloons, fireworks, gifts, lanterns, decorations, tickets and a wedding. Excludes toys (`toy-game`) and prizes (`award`).","party popper","A teddy bear: it is a `toy-game` item."),
]
def entry(gid,label,d,s,ex,nm):
    return f"### {label} (`{gid}`)\n\n- **Definition**: {d}\n- **Scope**: {s} ({cnt[gid]} of 902 pictures)\n- **Example**: [catalogue.json: {ex}]({EX})\n- **Near miss**: {nm}\n- **Kind**: property\n- **Facet**: `subject-group`\n- **Status**: candidate\n- **Warrant**: round `stage2-round-2`: two drafting families agreed on 188 of the 207 labels of the split groups and the drafting agent decided the rest; flashtap catalogue.json category field.\n- **History**: {H}\n"
# drop the two retired entries
for old in ("household-office","play-celebration"):
    t = re.sub(rf"### [^\n]+\(`{old}`\)\n.*?(?=^### |^## )", "", t, flags=re.M|re.S)
# insert the new ones before the time entry
pos = t.index("### time (`time`)")
t = t[:pos] + "\n".join(entry(*n) for n in NEW) + "\n" + t[pos:]
# references in the other entries
t = t.replace("a christmas tree used as a decoration (`play-celebration`)","a christmas tree used as a decoration (`party-festival`)")
t = t.replace("an umbrella (`household-office`)","an umbrella (`home`)")
t = t.replace("a jar or bottle that only holds it (`household-office`)","a jar or bottle that only holds it (`home`)")
t = t.replace("A suitcase: it is a `household-office` thing carried, not worn.","A suitcase: it is a `home` thing carried, not worn.")
t = t.replace("Excludes furniture and stationery (`household-office`).","Excludes furniture (`home`) and stationery (`office`).")
t = t.replace("A desk: it is `household-office`.","A desk: it is a `home` thing.")
t = t.replace("a wall clock as furniture (`household-office`)","a wall clock as furniture (`home`)")
t = t.replace("A calendar: it is a `household-office` thing.","A calendar: it is an `office` thing.")
t = t.replace("a toy copy of one (`play-celebration`)","a toy copy of one (`toy-game`)")
# counts everywhere
for gid,n in cnt.items():
    t = re.sub(rf"(### [^\n]+\(`{re.escape(gid)}`\)\n.*?\()\d+( of 902 pictures\))", lambda m: f"{m.group(1)}{n}{m.group(2)}", t, count=1, flags=re.S)
t = re.sub(r"Eleven subject groups replace.*?can choose\.", "Sixteen subject groups replace flashtap's (Noto's) five (stage 2, rounds 1 and 2): `animal`, `plant`, `sky-weather`, `food`, `place`, `vehicle`, `clothing`, `tool-device`, `home`, `office`, `money`, `sport`, `toy-game`, `award`, `party-festival`, `time`. Round 1 had `household-office` and `play-celebration`; Jonathan asked for them to be split (home is not office, toys are not medals).", t, flags=re.S)
t = t.replace("the eleven subject groups that split flashtap's five","the sixteen subject groups that split flashtap's five").replace("Eleven values, a split of","Sixteen values, a split of")
G.write_text(t)
print({k:v for k,v in cnt.items()})
