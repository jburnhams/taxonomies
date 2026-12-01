# Learning taxonomy stage 2b, round 1 (applied-theme): independent rating task

Classify every item below using ONLY the definitions provided in this prompt.
Pick exactly ONE value ID per item (or `unsorted` only if no value fits).
Output ONLY a valid CSV block with header: `id,applied-theme,note`
Keep `note` empty unless you hesitated between two values (name them briefly without commas).

## `applied-theme` — Which cross-cutting applied capability theme does this item develop?

- **`oracy`** (oracy): Oracy is an applied theme covering articulating ideas, listening attentively and engaging in structured spoken discussion across every subject. Matches England NC 2026 framework pp. 14–15 (*Oracy — speaking, listening and communicating*): expressing ideas, listening, debating, performing and subject-specific spoken vocabulary. Excludes silent reading comprehension. Near miss: Decoding printed words aloud from a phonics list: word reading, not `oracy`.
- **`media-literacy`** (media literacy): Media literacy is an applied theme covering analysis, verification and responsible creation of media content in the presence of bias and misinformation. Matches England NC 2026 Table 2 (*Media Literacy*): English bias/persuasion analysis, history source interpretation, citizenship media rights and computing manipulation. Excludes general digital tool use (`digital-ai-literacy`). Near miss: Using GIS software to plot rainfall on a digital map: digital tool use, so `digital-ai-literacy`.
- **`digital-ai-literacy`** (digital AI literacy): Digital AI literacy is an applied theme covering confident, creative and critical use of digital technology and artificial intelligence across subjects. Matches England NC 2026 Table 2 (*Digital and AI Literacy*): computing solutions, GIS digital mapping, scientific modelling, digital creation and evaluating AI-generated content. Excludes financial calculation (`financial-literacy`). Near miss: Identifying persuasive rhetoric in a printed newspaper editorial with no digital/AI element: that is `media-literacy`.
- **`financial-literacy`** (financial literacy): Financial literacy is an applied theme covering money calculation, financial decision-making and resilience against financial scams across subjects. Matches England NC 2026 Table 2 (*Financial Literacy*): maths money and change, citizenship economic decisions, and RSHE protection from financial exploitation. Excludes general arithmetic unrelated to money (`numeracy-across-curriculum`). Near miss: Adding two-digit numbers in an abstract sum without money context: pure maths, not `financial-literacy`.
- **`learning-how-to-learn`** (independent learning): Independent learning is an applied theme covering metacognitive understanding of memory, practice, habits, emotions and self-regulation across subjects. Matches England NC 2026 Table 1 (*Setting children up for the future: learning how to learn*): understanding spaced recall, working-memory limits, habit formation and questioning unhelpful thoughts. Excludes spoken discussion (`oracy`). Near miss: Explaining a science prediction aloud to a partner: spoken communication, so `oracy`.
- **`numeracy-across-curriculum`** (cross-curricular numeracy): Cross-curricular numeracy is an applied theme covering the application of mathematical fluency, measurement, data and reasoning inside other subjects. Matches England NC 2026 framework p. 13 (*Numeracy and mathematics*): using graphs, measurements, scales, timelines and probability in science, geography, history and D&T. Excludes money-specific decisions (`financial-literacy`). Near miss: Calculating change from £5 in a shop problem: money-specific, so `financial-literacy`.

## Items (30 items)

- **t01**: Use GIS digital mapping software to plot and analyse geo-located rainfall data in geography.
- **t02**: Design a simple digital solution in computing and evaluate the impacts and risks of AI systems.
- **t03**: Use scientific modelling and data visualisation tools on a computer to explore climate data.
- **t04**: Create digital artwork and music using software tools while understanding digital privacy and consent.
- **t05**: Evaluate how AI-generated content is produced and judge the trustworthiness of AI outputs.
- **t06**: Combine £ and p coins to pay exact amounts and calculate change in a shop problem.
- **t07**: Compare bank account interest rates and make informed personal budgeting decisions in citizenship.
- **t08**: Recognise online financial scams, gambling traps and financial exploitation in RSHE.
- **t09**: Calculate percentage discounts and compare unit prices to decide which product is better value.
- **t10**: Understand wages, taxes and household budgeting to prepare for adult financial choices.
- **t11**: Analyse how language is used to persuade or manipulate readers and identify disinformation in news articles.
- **t12**: Evaluate competing historical sources for author bias, provenance and selective omission.
- **t13**: Identify fake or AI-generated social media accounts and assess online source credibility.
- **t14**: Understand copyright, editorial framing and algorithmic recommendation bias in online media.
- **t15**: Distinguish factual reporting from opinion and mal-information across print and broadcast media.
- **t16**: Learn that regular spaced recall strengthens long-term memory even after a skill feels mastered.
- **t17**: Understand working-memory limits and how connecting new ideas to prior knowledge speeds learning.
- **t18**: Notice and question unhelpful thoughts after a mistake by asking 'what is the evidence for this?'.
- **t19**: Plan, monitor and evaluate one's own study strategies before and after a difficult task.
- **t20**: Understand how sleep, stress and habit cues influence attention, memory consolidation and persistence.
- **t21**: Participate in a structured class debate, listening to others and justifying a viewpoint aloud.
- **t22**: Articulate a scientific explanation clearly using accurate spoken subject vocabulary in group talk.
- **t23**: Retell a familiar story aloud with expression and respond to peers' questions in circle time.
- **t24**: Present a persuasive speech to an audience, adapting tone and register for the listeners.
- **t25**: Manage a small-group discussion by building on, clarifying and politely challenging classmates' ideas.
- **t26**: Plot experimental temperature measurements on a line graph and read off trends in science.
- **t27**: Use map scales, bearings and coordinates to calculate real-world distances in geography.
- **t28**: Construct and interpret chronological timelines spanning centuries and BCE/CE dates in history.
- **t29**: Measure ingredients accurately in grams and millilitres and scale a recipe proportionally in D&T.
- **t30**: Use probability and percentages to interpret health risk statistics in biology and citizenship.
