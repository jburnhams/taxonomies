import csv,groups
rows=[r for r in csv.DictReader(open("../../concepts.csv")) if r["subject_group"] in ("household-office","play-celebration")]
g="\n".join(f"- {k}: {v}" for k,v in groups.GROUPS.items())
p=f"""You are drafting a naming list for a library of simple illustrations. Do NOT use any tools or web search.
Give each picture name below exactly one subject group from the list. Most belong to one of the seven groups home, office, money, sport, toy-game, award, party-festival, but if a name clearly belongs to another group in the list, use that.

Subject groups:
{g}

Output ONLY CSV with the header `id,group` and one row per id, in id order. No commentary.

Names:
"""+"\n".join(f"{r['id']}: {r['name']}" for r in rows)
open("draft-prompt.md","w").write(p); print(len(rows))
