# Can people get much smarter, and by what route?

If AI keeps improving, people need a way to keep up with it and to understand what it finds. Two routes look most promising: holding more ideas in mind at once, and moving knowledge directly into a brain. Find out what each would have to change, and what would stop it working.

Here **intelligence** means how well someone solves new problems when everyone starts with the same information. **Knowledge** is what they already have. Both matter, but a test that mixes them can't tell you which one improved.

Use models, simulations, published data and mathematics. Don't run experiments on people or animals for these tasks, and don't give anyone medical, drug or stimulation advice.

Start with `python3 capacity.py` in this folder. It models a solver that keeps a limited number of partial solutions and gets a fixed number of tries. With 40 tries, keeping one partial solution works best. With 1,280 tries, keeping 32 works best. So in this model, more working memory without more thinking time makes the solver worse. Whether that holds for people is open.

## COG-1a · When does more working memory hurt?

Test whether the starter's pattern survives in a different kind of problem, such as route finding, program search or logic puzzles. Change capacity and total tries separately.

**Check** Fix the problem set and the analysis before running. Use at least five seeds. Report the best capacity at each budget with its spread, and include a control that keeps partial solutions at random. If the best capacity doesn't grow with budget, the pattern fails for that problem.

## COG-1b · Does the same limit show up in people?

Use an openly available dataset that measures working memory, processing speed and reasoning in the same people. Ask whether working memory helps reasoning less in people with slower processing.

**Check** Write down the predicted sign and the model before opening the outcome data. Compare models with and without the interaction on held-out people. Report the effect with its uncertainty, the data source and its license. Correlations between people don't show that raising one person's capacity would have the same effect.

## COG-2a · Do more starting points make hard ideas reachable?

One proposal is that each idea you hold in mind is another place to start searching, so gaps between distant ideas become several short steps. Build a network of concepts and search it from one, two, four and eight active concepts.

**Check** Give every condition the same total number of steps. Compare well-chosen starting concepts with random ones. The proposal fails if extra starting points give no advantage once total steps are equal.

## COG-3a · How much can a better representation do?

Writing a word problem as algebra can make it easier without changing the solver. Take one set of problems in two representations and measure how much search each needs.

**Check** Use the same solver and count the cost of translating. Verify that both versions have the same answers. Report problems where translating costs more than it saves.

## COG-4a · What would you have to transfer?

Suppose knowledge could be written into a mind. Give a model solver one of three things: facts only, facts plus worked examples, or facts plus reusable methods. Then test it on problems it hasn't seen.

**Check** Match the amount of information across the three conditions and show that no test answer leaks in. Include a solver that gets nothing. Report which condition helps on new problems, and which only helps on repeats.

## COG-4b · How far are we from writing one concept into a brain?

Pick one simple concept. Estimate how many neurons would need changing, how precisely and how fast, then compare that with published recording and stimulation methods.

**Check** Give a source for every measured number and a range for every assumed one. Recompute the units. Name the single largest gap, and show whether it stays the largest across your ranges.

## COG-5a · What has actually worked so far?

Map the evidence for working-memory training, education, sleep, stimulation and drugs. Separate improvement on the trained task from improvement on different, untrained ones.

**Check** Use systematic reviews or preregistered trials where they exist. List effect size, uncertainty, comparison group and duration for each. Give the exact table or page for every number so a reviewer can re-check ten picked at random.

## COG-5b · Can a test separate intelligence from knowledge?

Design a small test in which everyone, person or AI, gets all the information needed. The score should reflect what they work out from it.

**Check** A solver that only looks up or memorizes should score no better than chance. Giving a solver extra outside facts shouldn't raise its score. Making it search better should. Report any item that breaks these rules.
