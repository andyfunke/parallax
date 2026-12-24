# Parallax · When a win deserves reinforcement

Decision contract extending [the observation theorem](PROOF.md). A forward index records what could be chosen. Backward receipts establish what happened. A win alone cannot establish that the choice was sound.

## One recursion, two directions

Freeze the objective, horizon, risk limits, tolerances and evidence rules before selection. Use a finite DAG of execution occurrences. Give retries fresh IDs. Separate alternatives (choose one) from duties of the chosen plan (verify all).

```text
visit(v):
  index context, admissible alternatives, predicted I/O, costs and dependencies
  choose and record a plan using only decision-time information
  if no authorized plan exists, return HOLD
  visit required children in dependency order, once per occurrence
  if execution prerequisites are unmet, stop and propagate their verdict
  execute within authority and obtain an independent recipient observation
  trace receipts backward against the frozen plan
  return AND(B, J, X, S, verdicts of all required children)
```

Only the root can authorize reinforcement, once per decision and evidence version. Recheck freshness at commit. Invalidation suspends affected certificates through all ancestors. Keep trustworthy observations from every outcome for model fitting. Guard irreversible actions separately before execution.

**AND** returns FAIL on any established violation, PASS if all pass, HOLD otherwise. Missing, ambiguous or stale evidence cannot pass.

- **B · Provenance.** Match every required occurrence, ordered parent links, input/output identities, actor, revision, evidence and actual return. Reject conflicting or replayed receipts. Authenticate against independent records.
- **J · Composition.** Verify the actual handoff and combined effect. Two correct outputs can still be joined to the wrong recipients.

## X · Exostitiality

Model the recipient response $P(Y\mid x,\mathrm{do}(a))$. Work backward from the commissioned target $G(x)$ to find feasible actions, then predict their effects forward. Validate predictions on independent outcomes in the intended environment. Require causal support for comparisons.

Let $p_a=P(Y\in G(x)\mid x,\mathrm{do}(a))$. For a required reliability $0<\rho\le1$, X passes only with a validated model, an independently witnessed target hit and a lower bound $L_p(a)\ge\rho$. A witnessed miss fails this occurrence. If the upper bound falls below threshold, return FAIL. If the interval straddles the threshold, return HOLD.

**Proof of distance.** For required effects $E_i$, let $q_i$ condition on all earlier effects under the same context and action. The chain rule gives

$$
D=-\log_2 P(\cap_i E_i)=\sum_i -\log_2 q_i.
$$

Zero joint probability gives infinite distance. Count shared effects once. Since negative log decreases, $L_p\ge\rho$ exactly when $-\log_2 L_p\le-\log_2\rho$. This measures reliability, not receipt depth.

## S · Superlativity

Let $U$ be expected utility including costs and risk. Compare the chosen action $a$ with all feasible alternatives under the original information set. Use simultaneous utility bounds $[L_b,H_b]$ and a set $A^+$ covering every possibly feasible rival. Include a proved upper bound for unexplored branches or HOLD.

$$
R^+(a)=\max(0,\sup_{b\in A^+}H_b-L_a).
$$

Pass S if $R^+\le\epsilon$. Fail if a certified feasible rival has $L_b-H_a>\epsilon$. Otherwise HOLD.

**Proof of regret.** On joint coverage, every feasible rival satisfies $U_b-U_a\le H_b-L_a$. Taking the supremum proves the pass rule. The reverse bound $U_b-U_a\ge L_b-H_a$ proves the fail rule. A realized win supplies neither bound.

## Recursive guarantee

Assume sound witnesses, complete plans, valid causal models and joint coverage of all bounds across selection, nodes and repeated checks with probability at least $1-\delta$.

**Proof.** A passing leaf satisfies B, J, X and S. A passing parent requires every child certificate plus its own four checks. Induction in reverse dependency order proves the claim for every required occurrence, including shared children. Thus false certification implies coverage failure under the assumptions and has probability at most $\delta$. A summable allocation of valid per-check error budgets suffices by the union bound. Local optimality alone gives no global guarantee, so the root compares complete plans.

## Falsifier · Buying the pot

Pure bluff, 100-dollar pot, lose the bet when called. Assume known fold rates, risk-neutral utility and a reliability floor of 80%.

| Bet | Fold | Expected profit | Distance |
|---:|---:|---:|---:|
| $50 | 80% | $70 | 0.322 bits |
| $500 | 90% | $40 | 0.152 bits |

Profit is $U(b)=100p-b(1-p)$. A witnessed fold on the larger bet passes X but fails S for any regret tolerance below $30. With only the winning receipt and no supported rival estimate, S returns HOLD. Neither case reinforces the oversized bet.
