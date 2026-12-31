# Qualia · Synesthesia and dreams

[NCC program](../) · Qualia subprogram

Why does a particular experience feel the way it does? Consider someone for whom a black letter A evokes red. If the same A appears in a dream, does the red come with it?

Synesthesia lets us vary what evokes a color. Dreams let us ask what happens when the scene is generated during sleep. Together they offer a way to test which relationships a model must preserve across changes in input and brain state.

A matching color report can reflect a remembered association, a naming habit or a similar experience. Specify how you would distinguish these explanations. Even perfect agreement would leave the identity of the experiences open.

## Start here

Try NCC-1g with two fictional people. Ada matches 3 of 3 usable reports. Jo matches 2 of 4. The shuffled averages are 33.3% and 25.0%. Missing reports are excluded. An explicit absence of color counts as a mismatch. This exercise checks the scoring method only.

Run `python3 matches.py` from this folder. The example uses only the Python standard library.

## Synesthesia

### NCC-1b · Does the color follow the shape or its meaning?

CPB-047

Place the same ambiguous glyph between letters and then between digits. Compare a shape model with a symbol-identity model using one person’s waking color matches for S and 5.

**Check** · Predict each match before revealing the context labels. Check that the person read the glyph differently and that their S and 5 colors differ. Otherwise the trial cannot separate the models.

### NCC-1c · Can a learned association mimic a synesthetic match?

CPB-047

Compare a model that recalls a practiced color label with one that predicts a change in perceived color. Fit both to repeated letter–color choices.

**Check** · Hold out a new font and a brightness judgment. Specify what each model predicts beyond naming and flag any extra assumption needed to predict brightness.

### NCC-1d · Does the same rule extend to touch?

CPB-086

Model where a person reports touch when watching another person’s cheek being touched. Compare a rule based on the viewer’s visual field with one based on the observed body part.

**Check** · Reverse the viewing angle while keeping the anatomical side fixed. Predict the side of felt touch, include a no-contact control and separate felt touch from recognition of the observed side.

## Lucid dreaming

What changes at the instant you realize you are dreaming? Imagine looking at a red door. You recognize that you are asleep, yet the door stays red. Can awareness of dreaming change while the qualities of the scene remain stable?

### NCC-1i · What changes when lucidity begins?

CPB-064

Compare two models of the same ongoing scene. One predicts a jump in visual vividness when the dreamer recognizes the dream. The other predicts only a change in self-monitoring.

**Check** · Compare paired descriptions before and after the reported realization with matched nonlucid scene transitions. Score vividness and insight independently. If an eye signal marks the transition, vary the assumed delay between insight and signaling.

### NCC-1j · Can you know you are dreaming without controlling the dream?

CPB-064

Using published or synthetic records, score recognition of dreaming and success at intentionally changing an object separately. Distinguish failed attempts from cases where no change was attempted.

**Check** · Among attempted changes, tabulate all four combinations of insight and control. Identify which observations challenge a model that requires the two to occur together. Repeat with uncertain cases excluded.

### NCC-1k · Can a dreamer answer a new question during sleep?

CPB-084

Compare time-stamped responses to novel questions during verified REM sleep with a model of spontaneous signaling. Set the answer code and response window before looking at the correct answers.

**Check** · Report correct, incorrect, ambiguous and absent responses. Shuffle answer keys within each dreamer and compare with unprompted windows. Keep evidence of communication separate from evidence about what the dream felt like.

### NCC-1l · Can a lucid dreamer report a synesthetic color in real time?

CPB-047 · CPB-084

Design a test for someone whose waking letter–color pairings are stable. Ask for the color of a letter already in the dream, then compare a coded response with the waking map and the first waking recollection.

**Check** · Include trials asking for the remembered association instead of the experienced color. Counterbalance response codes. State when the two accounts predict identical answers and how you would treat an absent letter or signal.

## Dream recall

### NCC-1e · What survives the transition to waking?

CPB-084

Compare a signal given during a lucid dream with the first report after awakening. Use a published example or synthetic paired records. Keep the question and response code fixed.

**Check** · Tabulate agreement, disagreement, ambiguous signals and missing responses separately. Estimate the effect of a delay. A failed signal alone leaves the dream content unknown.

### NCC-1f · Was the dream empty or forgotten?

CPB-083

Build two accounts of a report that dreaming occurred without any remembered detail. One starts with sparse content. The other loses detail during recall.

**Check** · Match the initial rate of blank reports. Predict how that rate changes with recall delay or a neutral cue. Identify a result both models can explain and a measurement that could separate them.

## Across waking and dreaming

### NCC-1g · Does a synesthetic color recur in dreams?

CPB-047 · CPB-084

Fix each person’s waking symbol–color map before examining any dream reports. Compare the observed matches with all permutations of that person’s map. Keep symbols with no usable color report separate from explicit reports of no color.

**Check** · Run matches.py. Swap two waking colors, then repeat after removing all usable reports for one person. Explain how selective recall or remembering the waking map could produce apparent agreement.

### NCC-1h · Which color relationships transfer across states?

CPB-048 · CPB-064

Compare judgments of which two colors are most similar in waking perception, voluntary imagery and lucid dreaming. Use the same person’s choices and hold out some color triples.

**Check** · Predict the held-out rankings using a shared color space and separate spaces. Compare prediction errors with repeat judgments within each state. State which transformations the rankings cannot distinguish.

## Waking perception control

### NCC-1a · What determines the color someone sees?

CPB-050

Compare two accounts of why the same image can look different. Specify one change to the surrounding illumination cues while holding the target pixels fixed.

**Check** · Give the predicted direction of the color match for each account. Include a control with unchanged cues and flag any account that leaves the direction open.

## Contribute

Choose an ID, state two predictions and identify a result that would count against each. Include your data source, assumptions, checks and limitations. Label simulated records clearly. A finding that two models cannot be distinguished is welcome.

[Submission guide](../../../CONTRIBUTING.md) · [NCC results](../../../results/ncc/) · [Benchmark](https://dmsinstitute.org/research/consciousness/)

## Starting literature

These studies motivate the tasks. The waking-to-dream color test is an open proposal.

- [Voss et al. · Measuring insight and control in dreams](https://pubmed.ncbi.nlm.nih.gov/23220345/)

- [Dixon et al. · Meaning and synesthetic color](https://pubmed.ncbi.nlm.nih.gov/14607177/)

- [Konkoly et al. · Dialogue during REM sleep](https://pubmed.ncbi.nlm.nih.gov/33607035/)

- [Real-time reporting of visual experiences in dreams](https://pubmed.ncbi.nlm.nih.gov/41026873/)
