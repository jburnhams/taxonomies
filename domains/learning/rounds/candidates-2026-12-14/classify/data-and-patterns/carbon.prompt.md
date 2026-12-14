# Probe round: data-and-patterns

Classify each item into **exactly one** of the 16 terms below (use the term's id exactly as written), or `none` if no term fits. Each item is about one concept. Do NOT use any tools or external lookups. Output ONLY a CSV with header `id,term` (no markdown fences, no commentary).

## Terms

### `probability`
- **Definition**: Probability is a numerical measure of likelihood between zero and one inclusive.
- **Scope**: Count favourable outcomes over total outcomes only when equally likely.
- **Near miss**: Three unequal sectors need not give 3/8.

### `bar-chart`
- **Definition**: A bar chart is a display that uses bar lengths on a common scale to represent values.
- **Scope**: Compare categories with equally scaled bars.
- **Near miss**: A line joining successive temperatures shows change over time.

### `set-of-objects`
- **Definition**: A set of objects is a collection specified by membership.
- **Scope**: Order and repeated mentions do not change membership.
- **Near miss**: A sequence can distinguish repeated entries.

### `data-table`
- **Definition**: A data table is a display organising observations into labelled rows and columns.
- **Scope**: Labels determine what an entry measures.
- **Near miss**: An unlabelled list lacks the column meanings.

### `median`
- **Definition**: A median is a measure of centre found by ordering a nonempty list of numbers and taking the middle value or the mean of the two middle values for an even count.
- **Scope**: Keep repeated values. Exclude the line segment in a triangle that joins a vertex to the midpoint of the opposite side.
- **Near miss**: The mean of 1, 4, 10 is 5. Its median is 4.

### `tally`
- **Definition**: A tally is a count kept by marks, one mark per thing, with every fifth mark crossing the four before it.
- **Scope**: Includes tally marks and a tally chart (a table of tallies by category), made while counting and read by counting in fives. Excludes a chart of pictures (`pictogram`).
- **Near miss**: A pictogram of the same cars: pictures in rows, not marks.

### `block-diagram`
- **Definition**: A block diagram is a display that stacks equal blocks to represent counts.
- **Scope**: Each block has the same stated value.
- **Near miss**: One continuous scaled bar need not show unit blocks.

### `repeating-pattern`
- **Definition**: A repeating pattern is a sequence of objects, colours, shapes, sounds or actions in which a unit repeats.
- **Scope**: Includes copying, continuing, completing and making a pattern, and naming its unit (AB, ABB, ABC). The unit's structure is a `parameter-dimension`; the material (objects, drawn shapes, sounds) makes separate skills. Excludes ordering by size (`seriation`) and a pattern that grows (1, 3, 5).
- **Near miss**: Sticks put shortest to longest: ordered by size, so `seriation`.

### `seriation`
- **Definition**: Seriation is an ordering process that puts three or more things in order along one dimension.
- **Scope**: Includes ordering by length, height, size, weight or capacity, and fitting a new thing into an ordered row. Excludes grouping by attribute (`sorting`) and the screen behaviour that arranges items in a line (`sequence-order`).
- **Near miss**: Putting the days of the week in order: an order of time, not of a measured dimension.

### `pictogram`
- **Definition**: A pictogram is a chart that shows how many there are in each category by a row of pictures.
- **Scope**: Includes pictograms where one picture stands for one thing and where it stands for 2, 5 or 10, read and made by learners. Excludes a count kept by marks (`tally`) and a bar chart.
- **Near miss**: Tally marks for each fruit: a record of a count (`tally`), not a chart of pictures.

### `sorting`
- **Definition**: Sorting is a classifying process that puts objects or words into groups by one attribute.
- **Scope**: Includes sorting by colour, size, shape or kind, saying what each group has in common, and sorting again by another attribute. Excludes ordering things along one dimension (`seriation`) and the screen behaviour that drags items into sets (`sort-classify`).
- **Near miss**: Dragging pictures into hoops on screen: the interaction mechanic `sort-classify`, which can test sorting or other skills.

### `categorical-data`
- **Definition**: Categorical data is a collection of observations recorded as group labels.
- **Scope**: Labels can be ordered or unordered.
- **Near miss**: Exact heights in centimetres are measurements.

### `certainty`
- **Definition**: Certainty is a property of an event that occurs in every possible outcome.
- **Scope**: Use the stated sample space.
- **Near miss**: Rolling six is possible.

### `venn-diagram`
- **Definition**: A Venn diagram is a set diagram using regions to represent all membership combinations.
- **Scope**: Include intersections and the outside region.
- **Near miss**: A bar chart compares counts.

### `pie-chart`
- **Definition**: A pie chart is a circular display whose sectors show proportions of a whole.
- **Scope**: The sector angles total 360 degrees.
- **Near miss**: An arbitrary circle partition without proportional data.

### `statistical-range`
- **Definition**: A statistical range is a measure of spread equal to the greatest observation minus the least observation.
- **Scope**: Use a single unit throughout. A constant data set has range zero.
- **Near miss**: The median is 5. It describes the middle of the ordered data.

## Items

dat003: Children create their own alternating border of stamped triangles and circles and spot which missing shape breaks the recurring cycle.
dat048: Tap the rhythm drum, drum, bell, drum, drum, bell and ask pupils why keeping the two consecutive drumbeats in that exact order matters as the sequence continues.
dat047: Emphasise during the starter that membership alone defines the mathematical collection: listing the coins inside the pouch in a new order or naming the ten-pence piece twice never alters the collection itself.
dat041: Key Stage 1 learners build vertical towers of identical unit squares stacked directly above each option so that every single square represents the same stated count.
dat006: After grouping the autumn leaves by shape, ask the nursery group to empty the trays and divide the very same leaves anew according to their colour.
dat016: As each child names their preferred fruit, jot a vertical pencil stroke next to that fruit and slash diagonally across every fourth stroke with the fifth.
dat059: Remind Year 6 not to delete tied test marks before finding the middle observation in an ordered list, because every repeated value holds its own position.
dat015: During the weather topic, stick one yellow sun symbol onto the wall chart for every two sunny mornings so the class can read the monthly totals at a glance.
dat020: Represent a playground game survey using neat horizontal rows of miniature football drawings, with each drawing standing for two pupils.
dat018: Count the bundles of five crossed gate-marks beside each playground game on the clipboard sheet to find out how many children voted for skipping.
dat036: A learner scribbles 7, 11, 9, 14 and 8 down the back page of an exercise book with no titles, row names or units to explain what any figure stands for.
dat034: Consult the railway schedule grid, reading across the Plymouth row and down the Departure Time column to find when the morning express leaves.
dat058: Put these eight spelling scores in ascending order (4, 7, 5, 7, 9, 3, 6, 7) without discarding duplicates, then calculate the halfway value between the two central entries.
dat025: Year 6 pupils calculate central angles adding up to 360 degrees so each shaded wedge of a circular graphic reflects its exact share of the surveyed cohort.
dat042: Stack one uniform plastic cube per child above the labels Bus, Walk and Car on the floor mat, then count the identical stacked cubes in each tower to find the busiest travel choice.
dat030: Write each minibeast's name in the overlapping loops labelled Has Wings and Has Six Legs, remembering to place creatures with neither feature outside both loops.
dat064: Line up the nine daily rainfall totals from driest to wettest, keeping any equal amounts, and pick out the fifth reading sitting halfway along the arranged figures.
dat043: Use squared paper where each shaded unit tile stands for two library books, stacking tiles seamlessly upwards without gaps so Year 2 pupils can compare column heights by counting tiles.
dat033: Pupils organise experimental findings into a structured grid of titled columns and headed rows so every cell entry has an unambiguous meaning.
dat005: Learners classify everyday classroom items into distinct groups using a single shared property such as material or colour, and explain what unites each pile.
dat031: Check that pupils understand the four distinct regions formed by two intersecting ovals, including the exterior space for items excluded from both criteria.
dat024: Plot the greenhouse temperature recorded every hour from dawn until dusk and join consecutive dots with straight segments to track how the heat rose and fell over time.
dat061: Learners gauge the spread of a dataset by subtracting the smallest recorded value from the largest, converting all readings into one common unit first.
dat029: Learners place numbers into two overlapping hoops, using the shared middle zone for multiples of both three and five and the outer margin for numbers matching neither rule.
dat011: Practical note: fill five transparent jugs to different levels so small groups can line them up from least capacity to greatest capacity.
dat021: Year 3 learners draw equally wide rectangular columns rising from a baseline against a numbered vertical scale to compare book loans across four classes.
dat040: Measure each Year 6 runner's standing long jump with a tape measure and record every exact distance to the nearest centimetre.
dat056: When spinning a fair eight-section wheel numbered one to eight, compute the numerical chance, expressed as a fraction between nil and one, of stopping on a multiple of three.
dat046: Sam lists the members of a colour collection as red, blue and red again, whereas Priya lists blue and red. Explain whether Sam and Priya have specified the very same collection.
dat063: Remind the class during the investigation that even when every sunflower in the tray grows to the exact same height, subtracting the shortest reading from the tallest still yields a valid spread measure showing zero variation.
dat044: Display the number of visitors to four museums using unbroken shaded rectangular columns whose lengths are read off a continuous vertical scale marked in fifties.
dat050: A fair twelve-sided die is numbered from one to twelve. Work out the numerical chance, written as a simplified fraction, of rolling a prime number.
dat053: Learners identify events that must happen on every trial within a given sample space and distinguish them from outcomes that are merely very likely.
dat027: Remind the class to check with a protractor that all proportional slices around the centre sum to a full revolution before colouring the legend.
dat038: In geography, pupils record the dominant rock type at each coastal stop using descriptive labels such as chalk, granite or slate rather than numerical readings.
dat032: Show how many pupils travel to school by bus, bicycle, car or foot by drawing solid vertical columns measured against a shared numbered axis.
dat052: A tin holds exclusively green counters; explain why pulling out a green counter is guaranteed to happen whatever counter you pick from that sample space.
dat014: Year 2 pupils construct and interpret visual charts in which rows of matching mini-drawings display group totals, using keys of one, two, five or ten.
dat060: Using a ruler, draw a straight segment inside triangle PQR joining vertex P to the exact halfway point of side QR.
dat001: Thread coloured beads onto your string in the cycle yellow, green, green, yellow, green, green, then add the next six beads to keep the sequence going.
dat049: Year 6 learners quantify how likely an event is on a numerical scale running from 0 to 1, using the ratio of desired outcomes to all equally likely possibilities.
dat055: During the plenary, present a bag containing only red cubes so pupils see that drawing a red cube is assured in every outcome of that stated experiment.
dat035: Before the science investigation begins, help Year 4 sketch a neat two-way grid with clear row names and column headings specifying units for every recorded reading.
dat007: Put these animal picture cards into separate baskets by how many legs each creature has, then tell your partner the rule you used for every basket.
dat010: Compare the six ribbons on your desk and lay them side by side from narrowest to widest, then insert this blue ribbon where it belongs.
dat062: Four puddles measured 12 cm, 0.35 m, 24 cm and 19 cm across. Convert all measurements to centimetres and find the difference between the widest and narrowest puddle to describe how spread out the sizes are.
dat028: Cut a cardboard disc into eight equal-sized wedges and write a different spelling rule inside each wedge to build a classroom revision wheel.
dat057: Pupils arrange any non-empty batch of recorded scores from lowest to highest, retaining duplicate entries, to pinpoint the middle mark or average the two central marks whenever there is an even number of entries.
dat008: Software specification: build an interactive screen widget where learners drag digital cards into ringed zones, a mechanic that will be reused across spelling, phonics and number-bond quizzes.
dat022: Read the horizontal scaled strips showing average monthly rainfall across four British cities and determine which city received twice as much rain as Cardiff.
dat017: Stand by the school gate for ten minutes and record each passing bicycle with a single upright stroke, crossing diagonally through every batch of four strokes on the fifth sighting.
dat039: Circle the survey questions below that yield responses recorded strictly as named group labels, such as favourite genre or hair shade, rather than measured numbers.
dat045: Pupils recognise that a collection defined strictly by which items belong to it stays identical even when its members are listed in a different order or named more than once.
dat037: Distinguish numerical measurements from observations logged purely as named group labels, recognising that such labels may follow a natural order like small, medium, large or have no inherent order.
dat051: Warn the class only to form the fraction of favourable results over total results after checking that every outcome in the spinner trial is equally likely.
dat002: Lesson note: clap, stamp, click is our core rhythmic unit today; encourage the Reception group to echo the trio of actions and identify its ABC structure.
dat023: Model how to choose sensible intervals along the vertical axis before shading solid continuous columns whose heights correspond to each house team's points.
dat026: A circular breakdown of school club membership allocates a right-angled sector to choir and half the full turn to athletics. What fraction of the 120 club members belongs to choir?
dat004: Line up five wooden dowels from shortest to tallest so that every dowel stands slightly higher than the one before it.
dat009: Early-years learners arrange four or more everyday containers in sequence from lightest to heaviest and slot an extra tin into its rightful place in the line.
dat012: Inspect the tin of pencils and divide them into two separate pots: place every thick pencil in the blue pot and every thin pencil in the red pot without lining them up.
dat019: Pupils keep a live running count across categories using five-stroke clusters while observations arrive, then skip-count in fives to total each row.
dat013: Look at the chart of favourite school lunches where rows of little plate icons show each meal choice and one plate represents five pupils. How many more pupils chose pasta than jacket potato?
dat054: You roll a standard cube numbered one to six. Decide whether obtaining a score smaller than seven is guaranteed across all possible outcomes of this roll, and justify your reasoning.
