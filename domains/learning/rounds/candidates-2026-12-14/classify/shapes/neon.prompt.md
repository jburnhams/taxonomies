# Probe round: shapes

Classify each item into **exactly one** of the 17 terms below (use the term's id exactly as written), or `none` if no term fits. Each item is about one concept. Do NOT use any tools or external lookups. Output ONLY a CSV with header `id,term` (no markdown fences, no commentary).

## Terms

### `parallel-line`
- **Definition**: A parallel line is a straight line in the same plane as a given straight line that never meets it.
- **Scope**: Consider extensions beyond drawn endpoints.
- **Near miss**: Two short segments can be disjoint yet converge.

### `perpendicular-line`
- **Definition**: A perpendicular line is a straight line meeting a given line at a right angle.
- **Scope**: Orientation is arbitrary.
- **Near miss**: An intersection at 60 degrees.

### `polygon`
- **Definition**: A polygon is a closed plane figure bounded by straight segments.
- **Scope**: Use simple figures in primary geometry.
- **Near miss**: A circle has a curved boundary.

### `square-shape`
- **Definition**: A square shape is a rectangle whose four sides have equal length.
- **Scope**: Include rotated examples.
- **Near miss**: A 4 by 6 tile.

### `rectangle`
- **Definition**: A rectangle is a quadrilateral with four right angles.
- **Scope**: Include squares.
- **Near miss**: A skew parallelogram lacks right angles.

### `concave-polygon`
- **Definition**: A concave polygon is a simple polygon with an interior angle exceeding 180 degrees.
- **Scope**: A segment joining interior points can leave the figure.
- **Near miss**: A rectangle has no inward corner.

### `vertex`
- **Definition**: A vertex is a point of a shape where edges meet.
- **Scope**: Includes counting vertices of 2-D and 3-D shapes; plural vertices. Excludes the lines between them (`shape-edge`) and a node of the skill graph.
- **Near miss**: A cube's flat side: a `face`.

### `face`
- **Definition**: A face is a flat or curved surface of a 3-D shape.
- **Scope**: Includes counting faces and naming their 2-D shapes (a cube's faces are squares). Excludes the lines where faces meet (`shape-edge`).
- **Near miss**: The line along the top of a cube: an `edge of a shape`.

### `cuboid`
- **Definition**: A cuboid is a solid with six rectangular faces meeting at right angles.
- **Scope**: Include cubes.
- **Near miss**: A cylinder has a curved surface.

### `cube`
- **Definition**: A cube is a solid bounded by six equal square faces.
- **Scope**: Rotations preserve the solid.
- **Near miss**: A 1 by 2 by 3 block.

### `shape-edge`
- **Definition**: An edge of a shape is a line where two faces of a 3-D shape meet, or a side of a 2-D shape.
- **Scope**: Includes counting edges of 3-D shapes in KS1-KS2. Excludes a link in the skill graph (`prerequisite`, whose alias is "edge"), corners (`vertex`) and surfaces (`face`).
- **Near miss**: A cube's corner: a `vertex`.

### `three-dimensional-shape`
- **Definition**: A three-dimensional shape is a figure extending in three spatial dimensions.
- **Scope**: Include solids and their models.
- **Near miss**: A square is planar.

### `triangle`
- **Definition**: A triangle is a polygon with three sides.
- **Scope**: Corners must be distinct and noncollinear.
- **Near miss**: Lengths 1, 2 and 3 cannot enclose a region.

### `circle`
- **Definition**: A circle is a plane curve consisting of all points a fixed positive distance from a centre.
- **Scope**: Distinguish its boundary from the enclosed disc.
- **Near miss**: An oval with varying radius.

### `two-dimensional-shape`
- **Definition**: A two-dimensional shape is a figure confined to a plane.
- **Scope**: Use length and width without thickness.
- **Near miss**: A triangular prism extends out of the plane.

### `convex-polygon`
- **Definition**: A convex polygon is a simple polygon containing each segment joining any two of its points.
- **Scope**: Include boundary points.
- **Near miss**: An L-shaped region has a notch.

### `straight-line`
- **Definition**: A straight line is a line of constant direction without bends.
- **Scope**: A drawn segment represents part of the infinite line.
- **Near miss**: A circular arc changes direction.

## Items

sha040: A wooden building brick measures 2 cm by 4 cm by 6 cm, enclosed by six flat rectangular walls that join one another at right angles.
sha012: Mia tries to place a compass-drawn ring into the straight-sided closed outlines hoop, then realises every point along its smooth loop sits an identical reach from the pinhole in the centre.
sha013: Verify whether a simple straight-sided closed figure keeps every straight ruler chord drawn between any two spots on its interior or border completely within the figure.
sha048: Handling a wooden unit cube, Tariq glides his fingertip along the crisp straight ridge at the top where two square panels meet.
sha025: Recognise four-sided figures with 90-degree corners everywhere and sides sharing one identical length, including examples rotated through 45 degrees so a corner points downwards.
sha058: Pull a piece of twine taut between two playground cones and chalk the uncurving trail beneath it, noting that its direction never bends left or right.
sha065: Recognise when one straight line meets another at a quarter-turn right angle, regardless of whether the crossing is tilted diagonally or aligned with the page margins.
sha018: Sketch a four-sided dart outline on dotted paper and mark two spots inside it whose straight connecting stroke leaves the shaded interior.
sha023: Address the Year 3 misconception that a four-sided cutout with equal sides and 90-degree corners sits outside the wider family of right-angled quadrilaterals.
sha022: Test each four-sided card with a folded right-angle checker and ring every figure that has four quarter-turn corners, whether adjacent sides match in length or differ.
sha009: Distinguish simple closed flat outlines formed solely from straight border pieces from open zigzags and outlines that include curved arcs.
sha035: Clarify for Year 6 pupils working with a pair of compasses that the pencilled rim alone, rather than the shaded disc inside it, is the curve whose points all share one fixed radius from the middle.
sha063: Use the opposite rails of a wooden train track laid on a flat carpet to illustrate for Year 3 learners two straight tracks in one plane running side by side without ever crossing.
sha055: Assembling a skeleton triangular prism from cocktail sticks and clay peas, pupils realise each stick stands for one straight join between two panels rather than a clay meeting point.
sha039: Turning a wooden unit block around in her hands, Maya explains to her partner why every one of its six outer squares stays identical whichever way the block rests.
sha057: Recognise an unbending path that maintains one unchanging heading throughout, understanding that a pencilled ruler stroke shows just a finite stretch of an endless path.
sha015: Show Year 5 learners that stretching an elastic band tightly around a cluster of nails yields a closed straight-sided outline with no inward dents, trapping every chord between boundary points inside.
sha034: Pin one end of a taut string to a chalk mark on the tarmac and sweep the other end right round to draw the smooth outer boundary keeping one unchanging distance from the centre.
sha045: Count the flat and curved outer surfaces of everyday solids, and identify the two-dimensional outline shown on each flat panel of a prism or pyramid.
sha042: Compare a cereal box, a rectangular rubber, and a six-sided wooden die. Do all three solids have six rectangular surfaces joining at 90 degrees?
sha007: Choose three objects from the modelling tray that you can wrap your fingers around from every side. How tall, wide, and deep does each object feel?
sha043: Remind Year 2 learners sorting recycled packaging that a shoebox, a domino, and a standard unit block all belong to the single family of six-panel right-angled box solids.
sha014: Mark any pair of dots inside or along the outer rim of this pentagon and link them with a ruler. Can you confirm that none of your drawn chords ever pass outside the outline?
sha011: Remind Year 4 pupils that pentagons, hexagons, and octagons all belong to one overarching family of flat closed outlines whose boundaries contain no curves.
sha050: Press a tiny ball of modelling clay onto every sharp tip where three ridges of your wooden block meet. How many clay balls did you place altogether?
sha002: During Reception carpet time, point out that shadows cast across the classroom wall spread sideways and upwards across one flat surface without rising outwards into space.
sha006: Holding a hollow wireframe pyramid beside a solid wooden cone, Year 1 learners notice that both models extend outwards through space rather than lying flat on a sheet.
sha026: When Leo calls a tilted four-sided wooden tile a diamond, the teacher invites the class to measure all four sides and test every corner to verify equal lengths and right angles throughout.
sha030: Plot three dots on your whiteboard that do not line up in a row, then join each pair with a ruler to enclose a three-sided flat region.
sha010: Stretch an elastic band around pegs on your geoboard to construct five different closed outlines built purely from straight segments. Reject any attempt whose sides cross over or bend.
sha005: Sort classroom solids and clay models, including cones, spheres, pyramids, and wooden packaging, according to how they occupy space across height, breadth, and depth.
sha038: Inspect a standard numbered die to check that all six flat square panels match in size, then build a matching hollow framework from twelve equal straws and eight clay blobs.
sha024: Hannah pushes the top bar of a hinged four-rod frame sideways until its slanted corners measure 70 degrees and 110 degrees, asking what specific quadrilateral she has formed now that none of the corners is a right angle.
sha016: On squared paper, Ben sketches an L-shaped six-sided outline and discovers a reflex inside angle of 270 degrees, so a ruler laid across the inward notch crosses empty space outside the figure.
sha020: Searching for a notched tile in the sorting hoop, Priya tests a five-sided cutout and finds that every ruler stroke linking any two spots inside or on its border remains wholly within the cutout.
sha046: Press each flat outer surface of a wooden pyramid into soft clay. How many stamped prints did you produce, and what flat shape appears in each print?
sha036: Looping thread around two separate drawing pins, a learner traces a stretched oval rim whose reach from the middle is longer towards the top and bottom than across the waist.
sha027: Draw a closed four-sided tile having 90-degree corners and sides each measuring 5 centimetres. Can you draw a matching second one turned diagonally across the grid?
sha066: Tuck the right-angled corner of a folded card into each tilted cross on your sheet. Which pairs of intersecting ruler strokes form an exact 90-degree angle?
sha019: Sorting paper stars and notched hexagons, Dev spots a dart-like tile with a 220-degree inside angle where a ruler bridging its two tips passes across empty table outside the tile.
sha054: Trace a red felt-tip pen along every straight seam where two flat surfaces of a cardboard parcel meet. How many coloured seams did you count in total?
sha021: Classify four-sided flat figures whose four corners are all 90-degree right angles, recognising that equal-sided examples belong in this family alongside elongated ones.
sha029: Construct closed flat figures from three straight segments joined at three separate points that do not all sit along one single line.
sha064: Two short ruler strokes on a worksheet do not touch as drawn, yet extending both strokes past their ends reveals that they cross at 90 degrees.
sha003: Which drawings on your worksheet lie completely flat across the paper with zero depth? Tick those and leave out the pictures of wooden blocks and balls.
sha051: Running a pencil around a pentagonal card, Nia taps each of the five pointed spots where two straight borders join and notes that the total matches the number of borders.
sha008: A pupil mistakes a flat vinyl sticker of a cloud for a solid object until the teacher explains that the printed picture stays strictly within one flat plane without any depth.
sha017: Identify simple closed outlines built from straight segments that feature at least one inward-pointing reflex corner wider than a half-turn.
sha062: Lay a clear ruler along each pair of ink marks on the worksheet and continue them right across the page. Which pairs keep an unchanging gap and never meet?
sha061: Identify pairs of straight paths lying on one flat sheet that will never intersect, testing them by extending both strokes past their drawn endpoints.
sha052: Asked to point to one of the sharp meeting spots on a large foam die, Ben instead rests his whole palm flat across the square panel displaying six spots.
sha004: Although its flat base rests neatly on the table, this cardboard tent-like prism rises upwards off the desk so you can measure its length, breadth, and height.
sha059: Help Year 3 pupils appreciate that drawing alongside a ruler produces a finite portion of an endless unbending path whose heading remains fixed from end to end.
sha044: Sorting kitchen packaging by specific solid name, Amir separates a sealed soup tin from the six-panel right-angled boxes because its middle curves smoothly around between two round ends.
sha060: A child sweeps a wide paintbrush through a curved rainbow arch across the easel, watching how the stroke's heading turns smoothly from start to finish.
sha032: Three plastic straws measuring 3 cm, 4 cm, and 9 cm are laid out in a failed attempt to enclose a three-sided region, because the two shorter straws cannot span the gap across the longest one.
sha047: Point out to Key Stage 1 children that a closed biscuit tin possesses two flat round surfaces plus one curved wrap-around surface, totalling three outer surfaces.
sha053: Count the straight or curved join lines along which pairs of outer surfaces meet on Key Stage 1 and Key Stage 2 solids, alongside the outer boundary segments of flat figures.
sha056: Asked to count the twelve straight seams on a cardboard box, Isla instead sticks a small gold star onto each of the eight sharp points where three seams come together.
sha031: Invite Year 2 children to collect three-sided road signs and wooden tiles from the maths box, checking that each example is closed and bounded by exactly three straight sides.
sha049: Count the pointed meeting spots where straight borders or ridges come together on both flat figures and solid models, practising the correct singular and plural mathematical names.
sha001: Classify flat paper cutouts such as hearts, crescents, and stepped silhouettes as planar figures having breadth and length yet zero thickness.
sha028: On grid paper, pupils shade a four-sided patio tile measuring four units across and six units down, checking that every corner forms a 90-degree turn.
sha037: Identify a solid enclosed by six identical square flat surfaces, confirming that rotating it onto an upturned corner preserves the exact same solid.
sha067: Spinning a plus-shaped pair of lolly sticks into a tilted X, Year 3 pupils check with a set square that the two sticks still join with a quarter-turn angle even when neither stick stands upright.
sha068: Two chalk lines cross in the playground at an acute angle of 60 degrees, leaving too narrow a gap for the right-angled corner of a set square to fit between them.
sha033: Trace the closed planar loop made of every point at an equal positive reach from a fixed central dot, distinguishing that curved outline from the filled interior disc.
sha041: Recognise solids bounded by six rectangular outer panels joining at 90-degree angles, understanding that equal-sided dice blocks belong within this same family.
