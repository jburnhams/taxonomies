# Pictures stage 2, round 1: subject group

Each item is the name of a picture a caller asks an illustration library for. Classify each into **exactly one** of the 11 values of `subject-group` below, or `Unsorted` if none fits.
Do NOT use any tools or external knowledge. Output ONLY a CSV with header `id,subject-group` (no markdown fences, no commentary), one row per item, sorted by id.

## Values

### `play-celebration`
- **Definition**: A play celebration is a subject group of concepts that are used for games, sport, parties and festivals.
- **Scope**: Includes balls, medals, trophies, toys, playing cards, party items and festival decorations. Excludes a musical instrument (`tool-device`). (88 of 902 pictures)
- **Near miss**: A trumpet: it is a `tool-device`.

### `vehicle`
- **Definition**: A vehicle is a subject group of concepts that are machines for travelling.
- **Scope**: Includes cars, buses, trains, aeroplanes, boats, bicycles and wheelchairs. Excludes the station or road they use (`place`). (64 of 902 pictures)
- **Near miss**: A bus stop: it is a `place`.

### `household-office`
- **Definition**: A household office is a subject group of concepts that are everyday things of a home or an office.
- **Scope**: Includes furniture, books, stationery, mail, money, bath items and cleaning items. Excludes a tool or electronic device (`tool-device`) and a toy (`play-celebration`). (119 of 902 pictures)
- **Near miss**: A laptop: it is a `tool-device`.

### `sky-weather`
- **Definition**: Sky weather is a subject group of concepts that are the sky, the weather or a natural element.
- **Scope**: Includes the sun, moon phases, stars, clouds, rain, snow, fire, water and mountains. Excludes a place built by people (`place`) and an umbrella (`household-office`). (60 of 902 pictures)
- **Near miss**: A weather vane on a roof: a `tool-device`.

### `tool-device`
- **Definition**: A tool device is a subject group of concepts that are tools, instruments or electronic devices.
- **Scope**: Includes hammers, phones, laptops, cameras, microscopes, musical instruments, medical items and keys. Excludes furniture and stationery (`household-office`). (124 of 902 pictures)
- **Near miss**: A desk: it is `household-office`.

### `clothing`
- **Definition**: Clothing is a subject group of concepts that are worn on the body.
- **Scope**: Includes shirts, shoes, hats, bags, jewellery and glasses. Excludes a tool kept in a pocket (`tool-device`). (52 of 902 pictures)
- **Near miss**: A suitcase: it is a `household-office` thing carried, not worn.

### `food`
- **Definition**: Food is a subject group of concepts that are things people eat or drink, or the dishes used to serve them.
- **Scope**: Includes fruit, vegetables, meals, sweets, drinks, plates and chopsticks. Excludes the plant it grows on (`plant`) and a jar or bottle that only holds it (`household-office`). (139 of 902 pictures)
- **Near miss**: An apple tree: it is a `plant`.

### `time`
- **Definition**: Time is a subject group of concepts that show a clock reading or a timer.
- **Scope**: Includes the clock faces for each hour and half hour, and the hourglass and timer. Excludes a wall clock as furniture (`household-office`). (28 of 902 pictures)
- **Near miss**: A calendar: it is a `household-office` thing.

### `animal`
- **Definition**: An animal is a subject group of concepts that are creatures.
- **Scope**: Includes mammals, birds, fish, insects, reptiles and imagined animals such as a dragon, with their faces and paw prints. Excludes the meat or eggs of an animal (`food`) and a toy copy of one (`play-celebration`). (135 of 902 pictures)
- **Near miss**: A roast chicken: it is `food`.

### `plant`
- **Definition**: A plant is a subject group of concepts that are plants or parts of plants.
- **Scope**: Includes trees, flowers, leaves, mushrooms and coral. Excludes a fruit or vegetable meant to be eaten (`food`) and a christmas tree used as a decoration (`play-celebration`). (33 of 902 pictures)
- **Near miss**: An apple: it is `food`.

### `place`
- **Definition**: A place is a subject group of concepts that are a building, a landmark or a scene.
- **Scope**: Includes houses, castles, stations, bridges, statues, cityscapes and maps. Excludes a vehicle that travels there (`vehicle`) and the weather over it (`sky-weather`). (60 of 902 pictures)
- **Near miss**: A bus: it is a `vehicle`.

## Items

- `p29`: knot
- `p51`: bow and arrow
- `p54`: pine tree
- `p09`: rain cloud
- `p08`: drum
- `p61`: shopping cart
- `p13`: ballet shoes
- `p49`: potted plant
- `p20`: woman’s clothes
- `p55`: two-thirty
- `p05`: grape
- `p10`: loudspeaker
- `p01`: construction
- `p25`: adhesive bandage
- `p53`: heart suit
- `p45`: sun behind cloud
- `p50`: safety vest
- `p60`: ginger root
- `p17`: candle
- `p11`: folding hand fan
- `p18`: fire engine
- `p52`: carp streamer
- `p44`: sparkles
- `p34`: ear of corn
- `p66`: club suit
- `p22`: honey pot
- `p63`: beach with umbrella
- `p26`: musical score
- `p36`: rose
- `p16`: sport utility vehicle
- `p48`: orca
- `p42`: doughnut
- `p31`: droplet
- `p65`: butterfly
- `p21`: landslide
- `p19`: tamale
- `p39`: seven o’clock
- `p37`: fuel pump
- `p43`: bug
- `p56`: leaf
- `p62`: four leaf clover
- `p12`: skateboard
- `p24`: clutch bag
- `p38`: package
- `p03`: bikini
- `p14`: lighthouse
- `p04`: hourglass done
- `p23`: sun with face
- `p28`: euro banknote
- `p47`: floppy disk
- `p41`: flashlight
- `p33`: hibiscus
- `p59`: sparkler
- `p27`: five-thirty
- `p32`: hourglass not done
- `p46`: brick
- `p06`: jellyfish
- `p07`: pig face
- `p64`: classical building
- `p58`: statue of liberty
- `p30`: hotel
- `p40`: eleven-thirty
- `p15`: giraffe
- `p02`: trombone
- `p57`: aerial tramway
- `p35`: auto rickshaw
