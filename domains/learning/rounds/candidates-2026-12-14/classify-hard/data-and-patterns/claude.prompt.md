# Probe round: data-and-patterns

Classify each item into **exactly one** of the 16 terms below (use the term's id exactly as written), or `none` if no term fits. Each item is about one concept. Do NOT use any tools or external lookups. Output ONLY a CSV with header `id,term` (no markdown fences, no commentary).

## Terms

### `data-table`
- **Definition**: A data table is a display organising observations into labelled rows and columns.
- **Scope**: Labels determine what an entry measures.
- **Near miss**: An unlabelled list lacks the column meanings.

### `bar-chart`
- **Definition**: A bar chart is a display that uses bar lengths on a common scale to represent values.
- **Scope**: Compare categories with equally scaled bars.
- **Near miss**: A line joining successive temperatures shows change over time.

### `certainty`
- **Definition**: Certainty is a property of an event that occurs in every possible outcome.
- **Scope**: Use the stated sample space.
- **Near miss**: Rolling six is possible.

### `venn-diagram`
- **Definition**: A Venn diagram is a set diagram using regions to represent all membership combinations.
- **Scope**: Include intersections and the outside region.
- **Near miss**: A bar chart compares counts.

### `seriation`
- **Definition**: Seriation is an ordering process that puts three or more things in order along one dimension.
- **Scope**: Includes ordering by length, height, size, weight or capacity, and fitting a new thing into an ordered row. Excludes grouping by attribute (`sorting`) and the screen behaviour that arranges items in a line (`sequence-order`).
- **Near miss**: Putting the days of the week in order: an order of time, not of a measured dimension.

### `repeating-pattern`
- **Definition**: A repeating pattern is a sequence of objects, colours, shapes, sounds or actions in which a unit repeats.
- **Scope**: Includes copying, continuing, completing and making a pattern, and naming its unit (AB, ABB, ABC). The unit's structure is a `parameter-dimension`; the material (objects, drawn shapes, sounds) makes separate skills. Excludes ordering by size (`seriation`) and a pattern that grows (1, 3, 5).
- **Near miss**: Sticks put shortest to longest: ordered by size, so `seriation`.

### `statistical-range`
- **Definition**: A statistical range is a measure of spread equal to the greatest observation minus the least observation.
- **Scope**: Use a single unit throughout. A constant data set has range zero.
- **Near miss**: The median is 5. It describes the middle of the ordered data.

### `set-of-objects`
- **Definition**: A set of objects is a collection specified by membership.
- **Scope**: Order and repeated mentions do not change membership.
- **Near miss**: A sequence can distinguish repeated entries.

### `sorting`
- **Definition**: Sorting is a classifying process that puts objects or words into groups by one attribute.
- **Scope**: Includes sorting by colour, size, shape or kind, saying what each group has in common, and sorting again by another attribute. Excludes ordering things along one dimension (`seriation`) and the screen behaviour that drags items into sets (`sort-classify`).
- **Near miss**: Dragging pictures into hoops on screen: the interaction mechanic `sort-classify`, which can test sorting or other skills.

### `tally`
- **Definition**: A tally is a count kept by marks, one mark per thing, with every fifth mark crossing the four before it.
- **Scope**: Includes tally marks and a tally chart (a table of tallies by category), made while counting and read by counting in fives. Excludes a chart of pictures (`pictogram`).
- **Near miss**: A pictogram of the same cars: pictures in rows, not marks.

### `median`
- **Definition**: A median is a measure of centre found by ordering a nonempty list of numbers and taking the middle value or the mean of the two middle values for an even count.
- **Scope**: Keep repeated values. Exclude the line segment in a triangle that joins a vertex to the midpoint of the opposite side.
- **Near miss**: The mean of 1, 4, 10 is 5. Its median is 4.

### `block-diagram`
- **Definition**: A block diagram is a display that stacks equal blocks to represent counts.
- **Scope**: Each block has the same stated value.
- **Near miss**: One continuous scaled bar need not show unit blocks.

### `probability`
- **Definition**: Probability is a numerical measure of likelihood between zero and one inclusive.
- **Scope**: Count favourable outcomes over total outcomes only when equally likely.
- **Near miss**: Three unequal sectors need not give 3/8.

### `pictogram`
- **Definition**: A pictogram is a chart that shows how many there are in each category by a row of pictures.
- **Scope**: Includes pictograms where one picture stands for one thing and where it stands for 2, 5 or 10, read and made by learners. Excludes a count kept by marks (`tally`) and a bar chart.
- **Near miss**: Tally marks for each fruit: a record of a count (`tally`), not a chart of pictures.

### `pie-chart`
- **Definition**: A pie chart is a circular display whose sectors show proportions of a whole.
- **Scope**: The sector angles total 360 degrees.
- **Near miss**: An arbitrary circle partition without proportional data.

### `categorical-data`
- **Definition**: Categorical data is a collection of observations recorded as group labels.
- **Scope**: Labels can be ordered or unordered.
- **Near miss**: Exact heights in centimetres are measurements.

## Items

dat002: Clap, stamp, clap, stamp: children join the circle and keep the actions going in the same way.
dat015: Colour a column for each fruit up to its number on the scale up the side.
dat012: Tip out the shells and make one pile of big ones and one pile of little ones.
dat008: On the tablet, slide every animal picture into the hoop where the app says it goes.
dat018: How many votes did football get? Count the gates in fives, then add the leftover strokes.
dat011: Peg the cards Monday to Sunday along the washing line, starting from today.
dat004: Build towers of 2, 4 and 6 cubes, then say how many cubes the next tower needs.
dat010: Three ribbons are lined up from short to long; where should this new ribbon go?
dat006: You grouped the autumn leaves by colour; now regroup them a different way and explain your choice.
dat020: Record the birds seen in a grid with columns headed Species and Number Seen.
dat017: Make a stroke each time a bird lands on the feeder, drawing a line across every group of five.
dat009: Which jug holds the most? Stand the four jugs in a line from least to most water.
dat007: Write each number in the overlapping circles for odd and greater than ten, using the middle and outside too.
dat003: Lay the drinking straws side by side so each one is a little taller than the last.
dat001: Red bead, blue bead, blue bead, red bead, blue bead, blue bead: which colour should you thread next?
dat019: Draw one little bird for every sighting, in the row for that kind of bird.
dat013: Each smiley face stands for two children; how many children chose apples at snack time?
dat016: Stack one cube per child above each colour card to show our favourite colours.
dat005: Put the buttons into groups and tell your partner what every button in each group shares.
dat014: Stick a drawing of your pet in the right row of the class chart, lined up with the others.
