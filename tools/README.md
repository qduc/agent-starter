# Compare paired trials

Use this optional Python 3.9+ tool in the starter checkout. Generated projects
do not include it.

Pick fresh tickets and freeze the checks, model, tools and budget before the
trial. Run the same request in separate clean sessions on the baseline and
candidate. Alternate which goes first. Have an independent evaluator check
each result, including unsuccessful attempts. Keep patches, check outputs,
interventions and infrastructure failures with your trial records. The tool
checks the CSV structure and cannot verify independence.

Save this synthetic example as `trial.csv` and run
`python3 tools/assess.py trial.csv` from the starter root.

```csv
ticket,arm,requested_met,regression,constraints_met,assisted,review_minutes
save,baseline,no,no,yes,no,6
save,candidate,yes,no,yes,no,4
reload,baseline,yes,no,yes,no,3
reload,candidate,yes,yes,yes,no,8
blank,baseline,yes,no,yes,yes,7
blank,candidate,yes,?,yes,no,?
```

Use the exact header and one row per arm per ticket. Keep retries separate
from this first-attempt comparison. Enter `yes` or `no` for each question.

- Did the requested behavior pass?
- Did any previously working behavior regress?
- Did the change meet all project constraints?
- Did anyone intervene to help the worker solve the ticket?

Record whole review minutes, including time spent reviewing failures. Use
`?` for any unknown answer or time. Only enter zero for observed zero effort.

An unassisted full success requires `yes,no,yes,no`. Each arm reports its
confirmed successes and recorded review time. The paired comparison counts
a win when only the candidate succeeded, a loss when only the baseline did
and a tie when both had the same success status. Any unknown answer makes
the pair incomplete. Missing review time affects only the effort totals.

Here each arm has one confirmed success. The candidate gained `save` and
lost `reload` to a regression. The `blank` comparison is incomplete.
The candidate's 12 recorded minutes omit one review, so the difference
from the baseline's 16 minutes cannot establish time saved.
