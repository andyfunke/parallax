# Ada casts Parallax

See the [contract register](CONTRACTS.md) for Ada’s receipt and runner obligations.

Ada uses Parallax to decide whether a successful procedure deserves credit. A worker can make progress twice and still choose a method worth 40 when another was worth 70. The [replay](replay.json) shows why Ada can protect Flow and withhold reinforcement at the same time.

Parallax is a read-only Python library. Ada chooses the continuation. Horus controls dispatch and release. The host authenticates observations and records any reinforcement exactly once.

## Try it

Python 3.10 or newer, standard library only. From this checkout run `python -m unittest -v`. Install with `python -m pip install .`.

```python
import json
from pathlib import Path
from parallax import checkpoint

data = json.loads(Path("replay.json").read_text())
data.update(ticket="decision-1", history=[[True, True, True]] * 2)
result = checkpoint("decision-1", data["revision"], data)
assert result["trajectory"] == "FLOW"
assert result["verdict"] == "FAIL"
assert result["trace"]["root"]["regret"] == "FAIL"
```

## One implementation

| Entry point | Responsibility |
|---|---|
| `Circuit` | Update only affected Boolean predicates as observations change. |
| `Epoch` | Track send, start, finish and actual acknowledgment against a frozen causal plan. |
| `cast` | Check the receipt, external effect, join, model, reliability and regret at every node of a decision DAG. |
| `checkpoint` | Bind a host observation to its decision ticket and revision, and classify progress separately. |
| `review` | Require both checkpoint qualification and a matching, complete execution tree. |

Only PASS makes a method eligible for credit. FAIL identifies a violated obligation. HOLD means the evidence cannot establish permission. A failed check dominates an unknown check. Use independently justified bounds, integer utility units and reliability in thousandths. The host must supply all feasible rivals and authenticate the actual recipient, action, effects and comparisons.

### Joining execution to a decision

Call `review(ticket, revision, evidence, epoch)` when the decision requires causal observation. Freeze the same tree in both inputs. The Epoch ID is the decision ticket. Each work ticket maps to a decision node ID, its owner to the recipient, and its finish evidence to the receipt's `locator`. Seal after the last root send. Finish a parent only after its children acknowledge. Preserve seal position and invalidations in the host journal. Revoke changed premises and recheck at commit.

The decision DAG may share a child. An execution tree needs a distinct read occurrence for each parent. The joined check withholds approval for an ambiguous mapping. See [the executable examples](test_join.py).

## Sources and migration

- [Panoptic at f3efd0a](https://github.com/andyfunke/panoptic/tree/f3efd0a8451942bfbf2364a6ca35b9fbdc158d17) supplied the observation primitives, seven tests, [proof and F01–F15](PROOF.md), and [reinforcement bounds](REINFORCEMENT.md).
- [Lovelace at 1196d82](https://github.com/andyfunke/lovelace/tree/1196d82a4ea38eb61076860b92c596cc71c6a500) supplied Ada’s spell, ten tests and the replay.

Both APIs now share [parallax.py](parallax.py). The legacy module only re-exports the original observation API. Use a clean environment to avoid two distributions owning `panoptic.py`. Existing pinned installations continue to use their recorded versions until explicitly migrated.
