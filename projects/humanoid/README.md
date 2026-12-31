# Can a humanoid under $1,000 build a better version of itself?

Find a design that meets the following requirements together, or show where a particular design fails. Contributors can tackle one task at a time. Keep all dimensions, materials, actuator choices and test conditions explicit so another contributor can combine results.

## Requirements

- Humanoid form with at least three digits per hand, including an opposable thumb and two fingers.
- Cost below US$1,000.
- Each arm handles more than 20 kg close to the body and 10 kg at full extension.
- Climb stairs at two seconds per stair and turn.
- Survive a fall without breaking and get back up.
- Keep the design simple enough for the robot to assemble itself. Give it the dexterity to build a slightly improved version of itself.

Actuation is open. Compare electric, cable, hydraulic, hybrid or other approaches. No specific height, joint count, runtime, stair dimensions or fall conditions are prescribed. State assumptions and report how changing them affects the result. Use calculation or simulation for load and fall tests.

## HUM-1a · Where does the arm run out of torque?

Run `python3 loads.py` here. Replace the illustrative distances with a dimensioned arm. Include link and hand masses, joint angles and the proposed transmission.

**Check** Reproduce the payload-only gravitational moments independently. Show how much additional moment comes from the arm itself. Evaluate both load cases and report the limiting joint, actuator capacity and uncertainty. Exactly 20 kg close in only reaches the boundary.

## HUM-1b · Can the parts budget close?

Build a priced bill of materials for a single complete robot. Identify reused parts, outsourced processes and tools separately. State source, date, quantity and currency for each line.

**Check** Recompute all subtotals, identify missing prices and show both cash outlay and replacement cost. Explain what changes the conclusion at $1,000. An incomplete lower bound below the cap leaves feasibility open.

## HUM-2a · Can it climb and turn?

Use one model for consecutive stairs and a turn on level ground. Specify riser, tread, turn angle, friction, start and end states. Separate steady climbing from the first and last steps.

**Check** Supply a replayable trajectory with step times, foot contacts, slips, peak joint loads and energy. Report the turn achieved and compare actuator limits with HUM-1a. Mark any external support or imposed motion.

## HUM-2b · Can it recover after impact?

Simulate a fall, inspect the resulting state and attempt a stand-up sequence from that same state. Specify orientation, surface, contact model and component failure limits.

**Check** Compare predicted loads with stated limits and replay the recovery without resetting the pose or repairing parts. Vary contact stiffness and time step. Report damage and recovery separately. Rigid-body animation alone leaves survival unresolved.

## HUM-3a · Can its own hands assemble the robot?

Choose a difficult operation from the actual design, such as starting a recessed fastener or routing a cable. Model the thumb, fingers, tool, part, fixture and available workspace.

**Check** Show grasp, alignment, engagement, release and withdrawal. Report clearance, required force, tolerance to misalignment and any human intervention. Include one failed configuration to locate the boundary.

## HUM-3b · Can it build a slightly better successor?

Give an assembly sequence from a declared inventory. List supplied subassemblies, fixtures and human steps. Identify a measurable improvement and record the comparison before testing.

**Check** Trace every assembly operation to a reachable grasp or tool action. Check for inaccessible fasteners, circular dependencies and tasks that require an already complete successor. Re-run the same cost, load, mobility, fall and assembly checks on the successor. Report unresolved dependencies even if the chosen metric improves.
