# Stroop Effect Experiment in Python

A simple version of the classic **Stroop task** from cognitive psychology, built from scratch in Python. The project goes through a full research cycle: designing an experiment, collecting reaction-time data, analysing it, and visualising the result.

![Result](stroop_result.png)

## Background

In the Stroop task (Stroop, 1935), a person sees a colour word, such as **RED**, printed in a coloured ink and has to name the **ink colour** while ignoring the word itself.

- **Congruent trial:** the word and the ink match (RED in red ink)
- **Incongruent trial:** the word and the ink differ (RED in blue ink)

Skilled readers read words automatically, so on incongruent trials the meaning of the word conflicts with the ink colour. The brain has to suppress the automatic response, which takes extra time. This slowdown is called the **Stroop interference effect**. It is widely used to study **selective attention** and **cognitive control**.

## Research question

Do people take longer to name the ink colour when the word and the colour do not match?

**Hypothesis:** Average reaction time will be longer on incongruent trials than on congruent trials.

## Method

**Participant:** 1 (the author, pilot run)

**Design:** Within-subject, with two conditions (congruent vs incongruent)

**Trials:** 40 in total (20 congruent, 20 incongruent), shown in random order

**Stimuli:** The words RED, GREEN, BLUE and YELLOW, printed in the terminal using exact RGB colour codes, so that the terminal theme could not change the colours

**Procedure:**
1. The participant presses Enter to start each trial.
2. A colour word appears in a coloured ink.
3. The participant types the first letter of the **ink colour** (`r`, `g`, `b` or `y`) and presses Enter.
4. The program records the response, whether it was correct, and the reaction time, measured with `time.perf_counter()`.
5. All trials are saved to a CSV file.

**Analysis:** Only correct trials were used for reaction time. The Stroop effect was calculated as:

```
Stroop effect = mean RT (incongruent) - mean RT (congruent)
```

## Results

| Condition   | Correct trials | Accuracy | Mean RT   |
|-------------|----------------|----------|-----------|
| Congruent   | 20 / 20        | 100%     | 1.046 sec |
| Incongruent | 17 / 20        | 85%      | 1.514 sec |

**Stroop effect: 468 ms**

Reaction times were about half a second longer on incongruent trials. All 3 errors happened on incongruent trials, and in each one the response matched the **word** instead of the ink. In those trials, automatic reading took over. Both findings support the hypothesis.

## Limitations

- **One participant.** This is a pilot run, so the result cannot be generalised yet.
- **Response method.** Typing a letter and pressing Enter adds motor time to every trial. This makes reaction times longer than in standard Stroop studies, which use a single key press.
- **No statistical test yet.** With more participants, a paired t-test could check whether the effect is statistically significant.
- **No practice trials.** The first few trials may include learning effects.

## Next steps

- [ ] Rebuild the task in **PsychoPy** for single-key responses and millisecond-accurate timing
- [ ] Add practice trials and instructions
- [ ] Collect data from 15-20 participants
- [ ] Analyse group data with pandas and run a paired t-test
- [ ] Look at the speed-accuracy trade-off and how RT changes across trials

## Files

| File | What it does |
|------|--------------|
| `strooppro.py` | Runs the experiment and saves the data to CSV |
| `analyse.py` | Reads the data, calculates mean RTs and the Stroop effect, and plots the graph |
| `data_1.csv` | Raw data from the pilot run |
| `stroop_result.png` | Bar graph of the results |

## How to run

```
python strooppro.py     # run the experiment
python analyse.py       # analyse the results (change the file name on line 6 if needed)
```

Requires Python 3 and matplotlib (`pip install matplotlib`). The colours work best in a terminal that supports RGB colour, such as the VS Code terminal or Windows Terminal.

## Reference

Stroop, J. R. (1935). Studies of interference in serial verbal reactions. *Journal of Experimental Psychology, 18*(6), 643-662.
