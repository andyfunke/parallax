# Ada’s Parallax contract register

Ada binds a decision before dispatch, checks acknowledgments after execution and records her disposition. Horus dispatches and stores the record. The independent recipient supplies the actual witness. An Ada receipt cannot certify its own effect.

| Obligation | Implementation | Check |
|---|---|---|
| Incremental predicates, shared gates and sparse updates | Circuit, conjunction | test_observation.Logic |
| Causal returns, sealed roots, visibility and veto | Epoch, CONTROLLER, ASCEND, CONVERGED | test_observation.Tunnel |
| Recursive observability, F01–F15 and host assumptions | [Proof](PROOF.md) | Logic and Tunnel cover the local claims. The host must challenge hidden dependencies. |
| Predictions, alternatives, reliability and regret | [Reinforcement](REINFORCEMENT.md), cast | test_parallax.Oracle |
| Separate coaching from credit | trajectory, checkpoint | test_parallax.Oracle |
| Match receipt, owner, tree and locator | review, runner_review | test_join.Cast and test_runner.Runner |
| Preserve disposition and evidence | decision_receipt | test_runner.Runner and the Chiron transport suite |
| Legacy imports | panoptic.py | test_runner.Runner.test_public_surface |

## Runner contract

Use the [decision example](test_runner.py). Bind ticket, revision, operator, root and the complete decision plan before acting. Keep a distinct execution plan per occurrence. Supply the authenticated receipts and comparable history at settlement. Each receipt needs a locator matching the finish evidence. The host supplies execution.plan as work ticket to [parent or null, recipient] and execution.events as causal Epoch.observe keyword records interleaved with "seal" and any "invalidate". A live operator journal takes precedence. A shared child requires separate read occurrences for joined review.

A standalone checkpoint remains available for analysis. The runner requires a joined PASS for credit. Keep trajectory independent. Persist the decision and trace by reference, reconcile late effects, invalidate changed premises and recheck before any external reinforcement. Never infer consumption from a dispatch or a coaching decision.

## Observation contract inherited from Panoptic 0.1.0

~~~python
from parallax import Circuit, Epoch

# Named falsifiers. A true output here means a violation.
c = Circuit({"premature": ("and", "emit", ("not", "ready"))},
            {"emit": False, "ready": False})
assert c.update({"emit": True})[0]["premature"]
assert c.update({"ready": True})[0] == {"premature": False}
assert c.update({})[1] == ()

e = Epoch("ticket", "rev", {"read": (None, "recipient")})
def event(action, **kw):
    e.observe("ticket", "rev", "read", "recipient", action, **kw)

event("send")
e.seal()
event("start")
event("finish", passed=True, evidence="receipt/42")
assert not e.report()["ascend"]
event("ack")
assert e.report()["ascend"]
~~~

### Contracts

- `Circuit(outputs, initial)` takes finite Boolean expression trees or equivalent JSON lists with binary and/or, unary not and named inputs. Supply every input exactly once. `update(delta)` returns a snapshot and the ordered gate indices evaluated. Empty deltas read cached outputs. Shared commuted subexpressions and repeated operands are reduced. Gate indices are local to a compilation. Recompile changed rules. No global minimum is claimed.
- `Epoch(epoch, revision, plan)` freezes an independently derived nonempty forest of unique work tickets mapped to (parent, node). Include join checks as duties. Only omit an unaffected node with a dependency proof pinned to that revision. Allocate separate occurrences for repeated work. Turn shared prerequisites into explicitly linked reads. Use a new plan for changed dependencies.
- The trusted coordinator records send before dispatch, start on receipt, finish with a Boolean judgment and resolved evidence locator, then ack on actual return. A parent cannot finish before all its children return. Seal after the final root send. Children can still start and send. Retain `events` plus the plan, seal position and invalidations externally. Reorder network messages into causal order and deduplicate by authenticated occurrence before replay. A protocol conflict poisons visibility. Call `invalidate()` when any premise changes.
- `report(actual=True)` checks whether an actual advancement was premature. Its facts distinguish sealed input, returned work, resolved duties, visibility and satisfaction. A negative verdict can converge. Missing work stays pending. Use only current reports, never a cached authorization.

This is a deterministic observer for bounded plans. The host owns authentication, plan completeness, durable storage, deduplication, crash recovery, synchronization with irreversible effects and the correctness of input predicates. No network transport or language-model provider is required. The observer cannot discover a hidden send from a silent channel.
