# Stage 3b Independent Classification Task (rater=openai, seed=302)

Classify each of the 32 unseen learning-exercise scenarios below on **three facets**:

## 1. `feedback-style` (pick ONE)
- `natural-consequence`: the simulated world, physical model or sensory environment reacts directly to the learner's action so they observe the outcome and self-correct without an explicit error message.
- `immediate-corrective`: direct right/wrong signal (tick, chime, highlight, buzzer or try-again cue) without extended explanation.
- `explanatory-hint`: targeted pedagogical hint, worked demonstration or misconception-specific explanation shown after an attempt.
- `conversational-coaching`: interactive turn-by-turn spoken or text dialogue (human or AI) that recasts, asks follow-up questions or nudges the learner forward.
- `open-reflective`: non-evaluative showcase, playback or reflective prompt with no right/wrong verdict.

## 2. `social-mode` (pick ONE)
- `small-group`: done by three or more learners participating together.
- `peer-pair`: done by two learners collaborating, taking turns or playing head-to-head.
- `adult-co-play`: done together with a parent, carer or teacher actively participating alongside the learner.
- `solo`: completed independently by one learner without another person actively participating.

## 3. `learning-setting` (pick ONE)
- `indoor-movement`: whole-body physical movement, dancing, balance, drama or active games in an indoor open floor space.
- `screen-seated`: seated or stationary interaction with a 2D or 3D screen (tablet, laptop, desktop or board) without physical manipulatives or whole-body movement.
- `vr-space`: immersive virtual reality or spatial augmented reality inside a headset.
- `outdoor-nature`: outdoor exploration, fieldwork, gardening, nature observation or outdoor physical play.
- `tabletop-hands-on`: hands-on manipulation of real physical objects, paper, blocks, art materials or instruments at a desk or table (with or without a companion camera/screen).

## Output format
Return **ONLY** valid CSV sorted by `id` (`d01`..`d32`) with this exact header and 32 rows (no markdown fences, no commentary):
`id,feedback-style,social-mode,learning-setting`

## Items

- **d09**: Two classmates sit at a desk with printed phonics tiles and a camera stand; when they spell 'shup' instead of 'ship', the app spotlights the middle vowel tile and plays the pure /i/ sound to guide their fix.
- **d30**: In a classroom hall, two children mirror each other's yoga balance poses in front of a pose-tracking screen; when a foot drops, a friendly on-screen diagram explains how widening the standing toes helps stability.
- **d06**: Seated alone with a Chromebook, a child solves missing-addend problems; when they enter the wrong digit, an animated number line pops up showing the exact jump from the first part to the whole.
- **d07**: At a kitchen table, a child builds a fraction wall from wooden strips while a mounted webcam checks it; when two strips do not match, the companion app highlights the gap and explains why the pieces must be equal.
- **d14**: Out in the school garden, two children test which paper boat design floats across a water trough; a poorly folded hull takes on water and tips over, prompting them to adjust the sides.
- **d04**: Two seven-year-olds sit at a shared tablet taking turns to tap prime-colour mixes in a speed quiz; each choice immediately shows a tick or cross and updates the score.
- **d29**: Inside a VR headset, two children in a shared virtual space co-build a bridge across a canyon; when an arch is placed off-centre the virtual blocks wobble and tumble into the ravine so they try a steadier layout.
- **d27**: Out in the playground, four children run a relay passing a foam baton around cones while an observer app sounds an immediate chime whenever a runner crosses the changeover line early.
- **d01**: Alone at a desk with a laptop, a Year 2 pupil taps the correct missing punctuation mark in a timed sentence drill; each tap immediately lights up green with a chime or shakes red with no explanation.
- **d26**: Four children stand in an indoor hall creating a body-percussion soundscape together; afterwards they listen back to the audio recording and share what surprised them, with no right or wrong mark.
- **d23**: In an indoor studio space, a parent and child improvise slow and fast scarf movements to orchestral music, then watch a replay clip together and chat about how the music made them feel.
- **d25**: Inside a VR headset, a child paints glowing 3D ribbons in mid-air around themselves, then steps back to admire their floating sculpture with no checklist or evaluation.
- **d28**: Out on a grassy field, a teacher and child fly a simple paper kite together; when the string goes slack the kite dips toward the grass, showing them to jog into the breeze without any verbal correction.
- **d11**: Seated alone with a gamepad, a pupil steers a 3D toy boat across a harbour; when they steer into a shallow sandbank, the boat gently bumps to a halt and the wind ripples show them to turn around without any error pop-up.
- **d20**: Two six-year-olds sit at a classroom table doing a guided storytelling dialogue with a voice tutor that asks each child in turn what their character will do next and gently nudges them to use time connectives.
- **d31**: Inside a shared VR headset gallery, four children collaborate to sort virtual fossils by era; when one fossil is placed in the wrong display case, a glowing note explains the clue in its shell ridge.
- **d15**: In an indoor gym hall, five children pass a beanbag across hoops to keep a rally going; if a throw is too hard it sails past the hoop, so they naturally soften the next toss.
- **d24**: Out in a local park, a child photographs interesting tree bark and moss patterns on a tablet; back on the bench the app displays a collage of their photos and asks what patterns they noticed.
- **d10**: Wearing a VR headset alone, a child labels parts of a giant virtual flower; if they place 'stem' on the petal, a glowing tooltip explains what the stem carries and points toward the stalk.
- **d16**: Wearing a VR headset, a child holds a live voice conversation with a virtual Tudor baker who asks what ingredients they brought, gently recasts their phrasing, and follows up with another question.
- **d13**: In a living-room open floor space, a child balances along a taped line while a wall camera tracks their posture; leaning too far makes their on-screen tightrope avatar wobble until they steady their arms.
- **d12**: At a table with real wooden gears and pegs, a child builds a crank mechanism on their own; when two gears jam instead of spinning, they see the teeth lock and reposition a peg to make it turn smoothly.
- **d03**: A parent and five-year-old sit side by side at a tablet doing rapid-fire bond-to-10 flashcards together; correct answers ding and advance immediately while wrong taps flash red.
- **d18**: A parent and four-year-old walk along a woodland footpath spotting seasonal signs; the parent asks open follow-up questions about why the leaves changed and builds on each answer in conversation.
- **d22**: At a desk with watercolours and thick paper, a child paints a stormy sea; afterwards they place it on the drying rack and answer an open prompt asking which brush stroke they enjoyed most.
- **d32**: Wearing VR headsets in a multi-user virtual village, three pupils take turns asking an AI market trader for supplies while the trader recasts their questions and asks follow-ups.
- **d17**: Seated with a tablet microphone, a child practises short spoken French greetings with an AI puppet that responds turn by turn, recasting mispronounced words in character and asking a new question.
- **d05**: A small group of four children gather around an interactive classroom board for a rapid buzzer quiz on capital cities; each tap triggers an immediate green tick or red buzzer.
- **d19**: At a tabletop art desk, a teacher and child take turns describing textures of clay sculptures, with the teacher asking probing questions about how pressing harder changes the imprint.
- **d08**: A parent and child sit at the dining table sorting real plastic coins into trays; when the child confuses a 2p and 10p coin, the companion app's audio hint explains how to check the numeral stamped on the face.
- **d21**: Seated alone with a tablet, a child arranges animal stickers into an imaginary jungle scene and records a voice narration; at the end the app plays their mini-movie back with no score or right/wrong verdict.
- **d02**: A child sits on the sofa with a tablet matching lowercase letters to capitals on their own; right taps turn bright gold and wrong taps buzz softly and bounce back with no hint.
