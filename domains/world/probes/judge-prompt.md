# Judge prompt: probe drafts for made-up game worlds

You are checking short draft sentences before they are used as test items. Do not look anything up and do not read any files.

The drafts are the kind of thing that is said about made-up towns in a family of games: the town's data (streets, buildings, rooms, furniture, forks in a drawer), what is typical of a kind of thing, what has happened while somebody plays, and how the data is kept. Each comes with a passage it rests on (`source_passage`, quoted from a design document, a data file or the games' code, with `cites`). A passage may be only the name of a thing in the town, or a list of the states or uses recorded for a kind of thing.

Score every draft on three questions:

- **faithful** (`yes` or `no`): could this sentence belong in these projects, given the passage? An invented instance (which player, which moment, a made-up small detail) is fine. `no` if the passage contradicts it, or it is about a thing or rule the passage gives no ground for.
- **plain** (`yes` or `no`): is it written in ordinary words, as somebody describing the town or the game would write it? `no` if it reads like a definition or a label being illustrated.
- **ambiguous** (`1`, `2` or `3`): how much would a careful reader have to think to say what size of thing it is about, what it tells you about that thing, and how widely it holds true? 1 = obvious, 3 = needs thought.

Then, if you would change the wording, give a **rewrite** (one sentence, same point); otherwise leave it empty.

Answer as CSV only, one row per draft, in the order given, quoting any field that contains a comma:

```
id,faithful,plain,ambiguous,rewrite,note
```

## Drafts

```csv
id,draft,cites,source_passage
p02,"A drawer is closed, open, locked or unlocked.",data/world/physical.csv,closed|locked|open|unlocked
p09,The cutlery drawer slides out by up to 0.35 m.,domains/world/market-world.json,"""upper_limit"": 0.35"
p29,High Street runs between Market and Station.,design/strataville.md,"{id: high_st, from: market, to: station, direction: both}"
p34,A copy of a fork takes over all of the first fork's facts except its ID.,design/strataville.md,Keep per-copy identities outside shared prototypes.
p18,You can sit on the benches in the market square.,domains/world/market-world.json,"""bench"""
p14,The robot postie is waiting two squares short of the red door.,web/src/games/post-island/rules.ts,Delivered means stopped on the (last) doormat after the last card.
p10,An umbrella folds up along its own length.,data/world/physical.csv,closed|open
p31,"Loading a district brings everything known about its streets, buildings and rooms.",design/strataville.md,Publish together.
p04,A jar may be full or empty.,data/world/physical.csv,closed|empty|full|open
p03,A candle is either lit or unlit.,data/world/physical.csv,lit|unlit
p20,Customers order at the display counter in Corner Bakery.,domains/world/market-world.json,Display Counter
p36,"Every fork keeps one ID for good, wherever it is put.",design/strataville.md,Each individually tracked fork gets its own world ID.
p27,The gate is too narrow for a delivery van and wide enough for a bicycle.,design/strataville.md,A mesh cannot tell us whether a gate admits delivery vans.
p13,"The squirrel has picked up the key, so the gate now lets it through.",web/src/games/treasure-maze/rules.ts,A locked gate on the way and the key that opens it
p08,The sign on the potion shop's door says closed when the town is first loaded.,design/strataville.md,What changed during play?
p05,In this save the cutlery drawer at 42 Market Row has been left half open.,design/strataville.md,Opening a drawer reveals its prepared contents.
p07,Meadow Cottage's front door starts the game unlocked.,data/world/physical.csv,closed|locked|open|unlocked
p33,Every fact about a building carries the number of the edition it was published in.,design/strataville.md,"Write the resolved graph, routing data, USD layers, reverse index and build manifest as one version."
p32,"Here is all we have on 43 Market Row: its size, its rooms, its doors and who lives there.",domains/world/market-world.json,43 Market Row
p28,A mouse can get into the bakery through the gap under the door.,domains/world/market-world.json,Corner Bakery
p26,A van can drive from exit 4 to the station but cannot come back up the ramp.,design/strataville.md,It cannot return up the one-way ramp.
p01,The bakery's front door is locked and will stay so until the player finds the key.,design/strataville.md,The door is locked and the delivery van is waiting.
p25,From the hallway of Meadow Cottage you can walk into the main room.,domains/world/market-world.json,portal_wall_partition_partition_door
p24,Behind the display counter is where the baker stands.,domains/world/market-world.json,Display Counter
p15,Stainless Fork #3 is in the drawer at 42 Market Row when the town is loaded for the first time.,domains/world/market-world.json,Stainless Fork #3
p30,The hallway of Meadow Cottage lies along the front of the house.,domains/world/market-world.json,Hallway
p11,"The player has put Stainless Fork #3 on the kitchen table, so it is no longer in the drawer.",design/strataville.md,Moving a fork records its new container and pose in the save.
p35,Swapping the bakery's sign changes how the shop looks and nothing else about it.,design/strataville.md,a changed shop sign rebuilds its appearance
p06,The kitchen chair at 42 Market Row got broken on this go.,data/world/physical.csv,broken|whole
p12,The piano is still on the depot floor and the sofa is already in the van.,web/src/games/freight-shift/depot.ts,Where each piece waits on the apron
p17,"If a later build removes something that a save mentions, the game reports it before loading.",design/strataville.md,"If a later build removes a saved entity, require an explicit migration or flag the unresolved ID before loading that save."
p22,"A jar can be opened, held and filled.",data/world/physical.csv,container|holdable|openable
p21,Plays are put on in the auditorium of Market Theatre.,domains/world/market-world.json,Auditorium & Stage
p16,"A save records only what a player has changed, never the whole town.",design/strataville.md,"Keep fixed sources, generated layers and deliberate overrides separate."
p23,The auditorium of Market Theatre has a stage at one end.,domains/world/market-world.json,Auditorium & Stage
p19,An elephant can be ridden and a cow cannot.,data/world/physical.csv,living|rideable
```
