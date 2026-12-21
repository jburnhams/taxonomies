"""One-off: write the eleven subject-group values and the new multi-sense entries into glossary.md (stage 2, round 1)."""
import re, csv, collections
from pathlib import Path
import senses
G = Path("../../glossary.md"); text = G.read_text()
rows = list(csv.DictReader(open("../../concepts.csv")))
cnt = collections.Counter(r["subject_group"] for r in rows)
EX = "https://github.com/jburnhams/flashtap/blob/cbc683c/src/flashtap/pictures/catalogue.json"
H = "2026-12-20 added (stage 2, round 1: the five catalogue groups split into eleven)."
GR = [
 ("animal","animal","An animal is a subject group of concepts that are creatures.","Includes mammals, birds, fish, insects, reptiles and imagined animals such as a dragon, with their faces and paw prints. Excludes the meat or eggs of an animal (`food`) and a toy copy of one (`play-celebration`).","cow","A roast chicken: it is `food`.","animals-nature (part)"),
 ("plant","plant","A plant is a subject group of concepts that are plants or parts of plants.","Includes trees, flowers, leaves, mushrooms and coral. Excludes a fruit or vegetable meant to be eaten (`food`) and a christmas tree used as a decoration (`play-celebration`).","sunflower","An apple: it is `food`.","animals-nature (part)"),
 ("sky-weather","sky weather","Sky weather is a subject group of concepts that are the sky, the weather or a natural element.","Includes the sun, moon phases, stars, clouds, rain, snow, fire, water and mountains. Excludes a place built by people (`place`) and an umbrella (`household-office`).","rainbow","A weather vane on a roof: a `tool-device`.","travel-places (part), animals-nature (part)"),
 ("food","food","Food is a subject group of concepts that are things people eat or drink, or the dishes used to serve them.","Includes fruit, vegetables, meals, sweets, drinks, plates and chopsticks. Excludes the plant it grows on (`plant`) and a jar or bottle that only holds it (`household-office`).","pizza","An apple tree: it is a `plant`.","food-drink"),
 ("place","place","A place is a subject group of concepts that are a building, a landmark or a scene.","Includes houses, castles, stations, bridges, statues, cityscapes and maps. Excludes a vehicle that travels there (`vehicle`) and the weather over it (`sky-weather`).","castle","A bus: it is a `vehicle`.","travel-places (part)"),
 ("vehicle","vehicle","A vehicle is a subject group of concepts that are machines for travelling.","Includes cars, buses, trains, aeroplanes, boats, bicycles and wheelchairs. Excludes the station or road they use (`place`).","taxi","A bus stop: it is a `place`.","travel-places (part)"),
 ("clothing","clothing","Clothing is a subject group of concepts that are worn on the body.","Includes shirts, shoes, hats, bags, jewellery and glasses. Excludes a tool kept in a pocket (`tool-device`).","shirt","A suitcase: it is a `household-office` thing carried, not worn.","objects (part)"),
 ("tool-device","tool device","A tool device is a subject group of concepts that are tools, instruments or electronic devices.","Includes hammers, phones, laptops, cameras, microscopes, musical instruments, medical items and keys. Excludes furniture and stationery (`household-office`).","hammer","A desk: it is `household-office`.","objects (part)"),
 ("household-office","household office","A household office is a subject group of concepts that are everyday things of a home or an office.","Includes furniture, books, stationery, mail, money, bath items and cleaning items. Excludes a tool or electronic device (`tool-device`) and a toy (`play-celebration`).","closed book","A laptop: it is a `tool-device`.","objects (part)"),
 ("play-celebration","play celebration","A play celebration is a subject group of concepts that are used for games, sport, parties and festivals.","Includes balls, medals, trophies, toys, playing cards, party items and festival decorations. Excludes a musical instrument (`tool-device`).","party popper","A trumpet: it is a `tool-device`.","activities, objects (part)"),
 ("time","time","Time is a subject group of concepts that show a clock reading or a timer.","Includes the clock faces for each hour and half hour, and the hourglass and timer. Excludes a wall clock as furniture (`household-office`).","six o’clock","A calendar: it is a `household-office` thing.","travel-places (part)"),
]
vals = ["## Subject group values (`subject-group`)\n"]
for gid,label,d,s,ex,nm,old in GR:
    vals.append(f"### {label} (`{gid}`)\n\n- **Definition**: {d}\n- **Scope**: {s} ({cnt[gid]} of 902 pictures)\n- **Example**: [catalogue.json: {ex}]({EX})\n- **Near miss**: {nm}\n- **Kind**: property\n- **Facet**: `subject-group`\n- **Status**: candidate\n- **Warrant**: round `stage2-round-1`: two drafting families agreed on 864 of the 902 labels and the drafting agent decided the rest; flashtap catalogue.json category field ({old}).\n- **History**: {H}\n")
a = text.index("## Subject group values"); b = text.index("## Concepts with more than one sense")
text = text[:a] + "\n".join(vals) + "\n" + text[b:]
have = set(re.findall(r"\(`([\w-]+)`\)", text))
add = []
for i,label,gid,head,d,s,nm in senses.SENSES:
    if gid in have or d is None: continue
    add.append(f"### {label} ({'`'+gid+'`'})\n\n- **Definition**: {d}\n- **Scope**: {s}\n- **Example**: [catalogue.json: {label}]({EX})\n- **Near miss**: {nm}\n- **Kind**: thing\n- **Status**: candidate\n- **Warrant**: flashtap catalogue.json (concept {i}, `{label}`); both drafting families of `stage2-round-1` found another common sense (design.md §4 step 1b). Etch heading: `{head}`.\n- **History**: 2026-12-20 added (stage 2, round 1).\n")
text = text.rstrip("\n") + "\n\n" + "\n".join(add)
text = text.replace("Values follow the five groups of the Noto emoji set that flashtap's catalogue uses.","Eleven values, a split of the five groups of the Noto emoji set that flashtap's catalogue uses.")
G.write_text(text)
print(len(add),"sense entries added")
