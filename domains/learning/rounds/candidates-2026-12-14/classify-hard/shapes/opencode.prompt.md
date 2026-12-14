# Probe round: shapes

Classify each item into **exactly one** of the 17 terms below (use the term's id exactly as written), or `none` if no term fits. Each item is about one concept. Do NOT use any tools or external lookups. Output ONLY a CSV with header `id,term` (no markdown fences, no commentary).

## Terms

### `cube`
- **Definition**: A cube is a solid bounded by six equal square faces.
- **Scope**: Rotations preserve the solid.
- **Near miss**: A 1 by 2 by 3 block.

### `face`
- **Definition**: A face is a flat or curved surface of a 3-D shape.
- **Scope**: Includes counting faces and naming their 2-D shapes (a cube's faces are squares). Excludes the lines where faces meet (`shape-edge`).
- **Near miss**: The line along the top of a cube: an `edge of a shape`.

### `cuboid`
- **Definition**: A cuboid is a solid with six rectangular faces meeting at right angles.
- **Scope**: Include cubes.
- **Near miss**: A cylinder has a curved surface.

### `vertex`
- **Definition**: A vertex is a point of a shape where edges meet.
- **Scope**: Includes counting vertices of 2-D and 3-D shapes; plural vertices. Excludes the lines between them (`shape-edge`) and a node of the skill graph.
- **Near miss**: A cube's flat side: a `face`.

### `two-dimensional-shape`
- **Definition**: A two-dimensional shape is a figure confined to a plane.
- **Scope**: Use length and width without thickness.
- **Near miss**: A triangular prism extends out of the plane.

### `straight-line`
- **Definition**: A straight line is a line of constant direction without bends.
- **Scope**: A drawn segment represents part of the infinite line.
- **Near miss**: A circular arc changes direction.

### `square-shape`
- **Definition**: A square shape is a rectangle whose four sides have equal length.
- **Scope**: Include rotated examples.
- **Near miss**: A 4 by 6 tile.

### `triangle`
- **Definition**: A triangle is a polygon with three sides.
- **Scope**: Corners must be distinct and noncollinear.
- **Near miss**: Lengths 1, 2 and 3 cannot enclose a region.

### `convex-polygon`
- **Definition**: A convex polygon is a simple polygon containing each segment joining any two of its points.
- **Scope**: Include boundary points.
- **Near miss**: An L-shaped region has a notch.

### `perpendicular-line`
- **Definition**: A perpendicular line is a straight line meeting a given line at a right angle.
- **Scope**: Orientation is arbitrary.
- **Near miss**: An intersection at 60 degrees.

### `polygon`
- **Definition**: A polygon is a closed plane figure bounded by straight segments.
- **Scope**: Use simple figures in primary geometry.
- **Near miss**: A circle has a curved boundary.

### `circle`
- **Definition**: A circle is a plane curve consisting of all points a fixed positive distance from a centre.
- **Scope**: Distinguish its boundary from the enclosed disc.
- **Near miss**: An oval with varying radius.

### `three-dimensional-shape`
- **Definition**: A three-dimensional shape is a figure extending in three spatial dimensions.
- **Scope**: Include solids and their models.
- **Near miss**: A square is planar.

### `parallel-line`
- **Definition**: A parallel line is a straight line in the same plane as a given straight line that never meets it.
- **Scope**: Consider extensions beyond drawn endpoints.
- **Near miss**: Two short segments can be disjoint yet converge.

### `concave-polygon`
- **Definition**: A concave polygon is a simple polygon with an interior angle exceeding 180 degrees.
- **Scope**: A segment joining interior points can leave the figure.
- **Near miss**: A rectangle has no inward corner.

### `shape-edge`
- **Definition**: An edge of a shape is a line where two faces of a 3-D shape meet, or a side of a 2-D shape.
- **Scope**: Includes counting edges of 3-D shapes in KS1-KS2. Excludes a link in the skill graph (`prerequisite`, whose alias is "edge"), corners (`vertex`) and surfaces (`face`).
- **Near miss**: A cube's corner: a `vertex`.

### `rectangle`
- **Definition**: A rectangle is a quadrilateral with four right angles.
- **Scope**: Include squares.
- **Near miss**: A skew parallelogram lacks right angles.

## Items

sha067: Draw two lines that both go straight up the page beside each other.
sha009: Sort closed figures into those made only from ruler lines and those with any curved part.
sha058: Draw part of a round outline with compasses and say whether the line keeps the same direction.
sha055: Put a dot on each spot where three lines of the box come together.
sha034: Draw an egg outline and compare its widest and narrowest parts.
sha062: Mark where the goalpost meets the crossbar and describe the angle between them.
sha035: Name the print left in the sand by the flat end of a cylinder block.
sha001: Recognise common shapes that lie entirely on a page, including those with curved and straight boundaries.
sha008: A child holds up a drawing of four equal sides and calls it a box; correct the mistake.
sha027: Tape six matching equal-sided tiles together to make a closed box.
sha063: Check that opposite sides of the tabletop match in length and every corner is square.
sha040: Measure the length, width and height of a cereal box and sketch its net.
sha047: Trace round one side of a block; is your drawing a solid or something lying on the page?
sha048: How many points does a square-based pyramid have where its lines come together?
sha051: Touch one flat side of the cube and say how many there are altogether.
sha005: Handle tins, boxes and balls and describe how they differ from pictures of shapes on paper.
sha010: Explain why a ruler-drawn outline with a gap between two sides does not belong in this family.
sha060: Find pairs of tennis court markings that run side by side and would never cross.
sha044: Count the flat surfaces on a tissue box and name the outline of each one.
sha022: Draw a pushed-over four-sided shape whose opposite sides match but whose corners are not square.
sha045: Press each side of a solid into playdough and name the print it leaves.
sha019: Count every point on a five-pointed star outline, including those that point inwards.
sha002: Which of these could you draw completely on a sheet of paper without any part sticking out?
sha003: Count the sides of each drawn shape and record the totals in the table.
sha016: Draw a straight-sided outline with one tip pushed inwards, like an arrowhead.
sha046: Tally the creases where the cardboard folds on an unopened cereal box.
sha025: Measure all four sides of a chessboard tile and check each corner with a right-angle tester.
sha056: Use a ruler to join two dots without any bend or wobble.
sha013: Pick any two dots inside each shape; does the ruler line between them always stay inside?
sha028: Join three straws at their ends to make closed shapes and compare the ones you make.
sha041: What solid shape is a house brick, and what do its six sides look like?
sha012: Draw a closed shape with ruler lines where one corner points in towards the middle.
sha014: Identify straight-sided shapes whose tips all point outwards, with no dents anywhere in the outline.
sha024: A child turns a sticky note onto its point and calls it a diamond; what is its proper name?
sha011: Describe the outline of a dinner plate, which has no straight parts anywhere.
sha021: On dotted paper, draw a four-sided shape with square corners but a long side and a short side.
sha064: Draw a line crossing this tilted one so they make a square corner.
sha065: Find pairs of streets on the map that cross to make four quarter turns.
sha049: Put a sticker on every pointy tip of the cereal box; how many stickers did you use?
sha020: Use a set square to check that every corner of the door outline is a quarter turn.
sha006: Can you find something in the classroom you could hold, turn over and look at from underneath?
sha061: Which opposite sides of the window frame stay the same distance apart all the way along?
sha023: Sort the tiles: which have four square corners and every side the same length?
sha026: Measure a 4 cm by 6 cm floor tile and check whether its corners are square.
sha059: Draw two ruler lines that would never meet however far you carried them on.
sha007: Count all the surfaces of a tin of beans, both the flat ones and the curved one.
sha052: Run your finger along each line where two sides of the box join and count them.
sha029: How many sides and how many tips does a road warning sign have?
sha036: Build a model of a dice from a net and check every side matches.
sha032: Use a pin, string and pencil to draw a round outline equally far from the middle all the way round.
sha037: Which building block looks exactly the same whichever way up you place it?
sha057: Sort these path drawings into those that never turn and those that change direction.
sha039: Name the shape you see on each side of a dice.
sha066: Two roads meet at 60 degrees; describe the angle between them.
sha043: A box has six sides that are all identical in size; what is it called?
sha054: In the learning map, draw an arrow from counting to adding to show which comes first.
sha033: When we name this shape, do we mean the rim of the plate or the whole plate?
sha042: Explain why a kitchen-roll tube is not a box shape, even though it has flat ends.
sha030: Name the kind of shape a tent-shaped chocolate box with three-sided ends is.
sha053: Use straws to build the skeleton of a dice; how many straws are needed?
sha018: Explain why the outline of a doorframe has no tips pointing inwards.
sha050: In the skill map, label each node with the learning step it stands for.
sha017: Find the inside angle in this six-sided outline that opens wider than a half turn.
sha038: Measure a block that is 1 cm by 2 cm by 3 cm and name the solid.
sha031: From one tip of a three-sided shape, draw a line meeting the opposite side squarely.
sha004: Sort the drawn outlines by how many pointed tips each one has.
sha015: Check whether a football has any dents or hollows anywhere on its surface.
