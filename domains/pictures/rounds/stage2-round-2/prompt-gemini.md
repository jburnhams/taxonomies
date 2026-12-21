# Pictures stage 2, round 2: subject group

Each item is the name of a picture a caller asks an illustration library for. Classify each into **exactly one** of the 16 values of `subject-group` below, or `Unsorted` if none fits.
Do NOT use any tools or external knowledge. Output ONLY a CSV with header `id,subject-group` (no markdown fences, no commentary), one row per item, sorted by id.

## Values

### `clothing`
- **Definition**: Clothing is a subject group of concepts that are worn on the body.
- **Scope**: Includes shirts, shoes, hats, bags, jewellery and glasses. Excludes a tool kept in a pocket (`tool-device`). (54 of 902 pictures)
- **Near miss**: A suitcase: it is a `home` thing carried, not worn.

### `time`
- **Definition**: Time is a subject group of concepts that show a clock reading or a timer.
- **Scope**: Includes the clock faces for each hour and half hour, and the hourglass and timer. Excludes a wall clock as furniture (`home`). (28 of 902 pictures)
- **Near miss**: A calendar: it is an `office` thing.

### `party-festival`
- **Definition**: A party festival is a subject group of concepts that belong to parties, festivals and ceremonies.
- **Scope**: Includes balloons, fireworks, gifts, lanterns, decorations, tickets and a wedding. Excludes toys (`toy-game`) and prizes (`award`). (26 of 902 pictures)
- **Near miss**: A teddy bear: it is a `toy-game` item.

### `home`
- **Definition**: A household item is a subject group of concepts that are everyday things of a house.
- **Scope**: Includes furniture, beds, baths, toilets, cleaning and washing items, lamps, doors, windows, mirrors, wall clocks, candles and umbrellas. Excludes paper and stationery (`office`), money (`money`) and a tool or device (`tool-device`). (40 of 902 pictures)
- **Near miss**: A pencil: it is an `office` thing.

### `award`
- **Definition**: An award is a subject group of concepts that are prizes.
- **Scope**: Includes medals, trophies, ribbons and rosettes. Excludes the sport or contest itself (`sport`). (10 of 902 pictures)
- **Near miss**: A football: it is `sport` equipment.

### `money`
- **Definition**: Money is a subject group of concepts that are used to pay.
- **Scope**: Includes coins, banknotes, payment cards and bags of money. Excludes the building where it is kept (`place`). (9 of 902 pictures)
- **Near miss**: A bank: it is a `place`.

### `sport`
- **Definition**: Sport is a subject group of concepts that are gear for ball games, racket games, snow and ice, or exercise.
- **Scope**: Includes balls, nets, rackets, skis, skates, gloves, weights and fishing and archery gear. Excludes a prize won at a sport (`award`) and a toy ball for play (`toy-game`). (29 of 902 pictures)
- **Near miss**: A trophy: it is an `award`.

### `toy-game`
- **Definition**: A toy game is a subject group of concepts that are toys, games or rides for play.
- **Scope**: Includes dolls, teddy bears, playing cards, dice, puzzles, video games, kites, yo-yos, slides and carousels. Excludes the equipment of a sport (`sport`) and party items (`party-festival`). (27 of 902 pictures)
- **Near miss**: A football: it is `sport` equipment.

### `vehicle`
- **Definition**: A vehicle is a subject group of concepts that are machines for travelling.
- **Scope**: Includes cars, buses, trains, aeroplanes, boats, bicycles and wheelchairs. Excludes the station or road they use (`place`). (64 of 902 pictures)
- **Near miss**: A bus stop: it is a `place`.

### `plant`
- **Definition**: A plant is a subject group of concepts that are plants or parts of plants.
- **Scope**: Includes trees, flowers, leaves, mushrooms and coral. Excludes a fruit or vegetable meant to be eaten (`food`) and a christmas tree used as a decoration (`party-festival`). (33 of 902 pictures)
- **Near miss**: An apple: it is `food`.

### `sky-weather`
- **Definition**: Sky weather is a subject group of concepts that are the sky, the weather or a natural element.
- **Scope**: Includes the sun, moon phases, stars, clouds, rain, snow, fire, water and mountains. Excludes a place built by people (`place`) and an umbrella (`home`). (60 of 902 pictures)
- **Near miss**: A weather vane on a roof: a `tool-device`.

### `tool-device`
- **Definition**: A tool device is a subject group of concepts that are tools, instruments or electronic devices.
- **Scope**: Includes hammers, phones, laptops, cameras, microscopes, musical instruments, medical items and keys. Excludes furniture (`home`) and stationery (`office`). (127 of 902 pictures)
- **Near miss**: A desk: it is a `home` thing.

### `office`
- **Definition**: An office item is a subject group of concepts that are paper and the things used with it.
- **Scope**: Includes books, notebooks, pens and pencils, files, mail, envelopes, calendars, charts, labels, pins and clips. Excludes a laptop or phone (`tool-device`) and money (`money`). (61 of 902 pictures)
- **Near miss**: A sofa: it is a `home` thing.

### `animal`
- **Definition**: An animal is a subject group of concepts that are creatures.
- **Scope**: Includes mammals, birds, fish, insects, reptiles and imagined animals such as a dragon, with their faces and paw prints. Excludes the meat or eggs of an animal (`food`) and a toy copy of one (`toy-game`). (135 of 902 pictures)
- **Near miss**: A roast chicken: it is `food`.

### `food`
- **Definition**: Food is a subject group of concepts that are things people eat or drink, or the dishes used to serve them.
- **Scope**: Includes fruit, vegetables, meals, sweets, drinks, plates and chopsticks. Excludes the plant it grows on (`plant`) and a jar or bottle that only holds it (`home`). (139 of 902 pictures)
- **Near miss**: An apple tree: it is a `plant`.

### `place`
- **Definition**: A place is a subject group of concepts that are a building, a landmark or a scene.
- **Scope**: Includes houses, castles, stations, bridges, statues, cityscapes and maps. Excludes a vehicle that travels there (`vehicle`) and the weather over it (`sky-weather`). (60 of 902 pictures)
- **Near miss**: A bus: it is a `vehicle`.

## Items

- `p10`: radio
- `p57`: coffin
- `p31`: 3rd place medal
- `p52`: ten-thirty
- `p64`: full moon face
- `p05`: wind chime
- `p09`: snowman without snow
- `p30`: synagogue
- `p49`: dumbbell
- `p21`: mountain railway
- `p11`: flag in hole
- `p16`: 2nd place medal
- `p45`: carousel horse
- `p61`: dollar banknote
- `p18`: canoe
- `p62`: woman’s hat
- `p22`: department store
- `p41`: alarm clock
- `p48`: post office
- `p82`: closed umbrella
- `p04`: trackball
- `p01`: panda
- `p47`: sunglasses
- `p78`: money with wings
- `p59`: sunset
- `p32`: cherry
- `p55`: goggles
- `p46`: field hockey
- `p13`: carp streamer
- `p84`: money bag
- `p14`: ice hockey
- `p65`: bubbles
- `p23`: ten o’clock
- `p29`: two o’clock
- `p77`: rice ball
- `p06`: stopwatch
- `p53`: brick
- `p72`: jack-o-lantern
- `p28`: magic wand
- `p96`: paperclip
- `p63`: red paper lantern
- `p69`: house with garden
- `p39`: artist palette
- `p50`: toothbrush
- `p79`: tornado
- `p02`: page facing up
- `p38`: shopping bags
- `p85`: cactus
- `p67`: bouquet
- `p37`: confetti ball
- `p20`: volleyball
- `p12`: tanabata tree
- `p95`: eleven o’clock
- `p26`: coat
- `p60`: baguette bread
- `p81`: adhesive bandage
- `p70`: wine glass
- `p33`: bone
- `p17`: rolled-up newspaper
- `p27`: treasure chest
- `p89`: microbe
- `p58`: shark
- `p80`: minibus
- `p44`: puzzle piece
- `p92`: file folder
- `p93`: three o’clock
- `p90`: cupcake
- `p35`: armchair
- `p36`: film frames
- `p19`: wastebasket
- `p66`: closed mailbox with raised flag
- `p86`: statue of liberty
- `p51`: chart decreasing
- `p83`: monorail
- `p87`: wilted flower
- `p43`: flower playing cards
- `p42`: oncoming taxi
- `p08`: deciduous tree
- `p73`: snowman
- `p68`: four leaf clover
- `p75`: bow and arrow
- `p15`: pound banknote
- `p24`: military medal
- `p25`: service dog
- `p54`: credit card
- `p40`: spade suit
- `p34`: sports medal
- `p76`: black bird
- `p03`: slice of cake
- `p74`: sled
- `p07`: fallen leaf
- `p91`: fog
- `p56`: 1st place medal
- `p94`: church
- `p88`: police car light
- `p71`: reminder ribbon
