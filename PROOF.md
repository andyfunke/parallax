# Why the tunnel recurs

## The major premise

Fix authority, revision, horizon and an admissible history set H including faults. Write T for the evidence projection and Q for the vector of decisions the contract requires.

$$
\exists D\; Q=D\circ T \quad\Longleftrightarrow\quad
\forall h,k\in H,\ T(h)=T(k)\Rightarrow Q(h)=Q(k).
$$

Forward, apply D to equal records. Backward, assign each record in the image its unique answer. Outside that image stop for reconciliation. This proves existence. Production needs an effective decoder. If two compatible histories disagree, keep that question open.

## The minor premise and induction

For each child i let its history be the restriction of the parent history to its occurrence. Suppose each child has a decoder. Suppose the parent question factors as

$$
Q_p(h)=f_p((Q_i(h_i))_{i\in I},J_p(h))
$$

and the parent record contains the indexed child observations and evidence decoding the join J. Include identity, multiplicity, order, scope, revision, exclusions and independent effects wherever required. Equal parent records give equal child answers and equal joins. Applying f gives equal parent answers. By the major premise the parent has a decoder. Induct on height from witnessed leaves through any finite forest. A finite DAG admits the same proof in topological order with edges indexed by occurrence. Feedback requires an independently proved fixed point or a finite unrolling with residuals.

The converse warning is operational. Two sends, two successful handlers and two receipts fit both A→A, B→B and A→A, B→A when the reader identities are erased. Only the first fulfills both recipients. Adding more counts cannot repair the missing join.

| Stage | Questions carried upward | Separating experiment |
|---|---|---|
| TestGen | Which jointly feasible predicates were actually compared? | Keep all pair projections, omit the only positive triple |
| Lowering | Which source occurrence licensed each effect? | Swap equal-looking clauses with different recipients |
| Inference | Which changed input reached which veto? | Keep the token, withdraw one remote prerequisite |
| Scheduling | Which unique ticket returned? | Replace one return with a duplicate sibling |
| Wiring | Did the intended reader consume this revision? | Keep send success, substitute a stale read |
| Healing | Did the fix preserve the frozen test? | Make the report green by changing its oracle |
| Delivery | What did the independent recipient receive? | Keep the producer receipt, suppress readback |

## Local execution

Compile the falsifier rows into an acyclic circuit. A signal change enqueues its direct readers. With Boolean adjacency M from signals to gates, the next candidate set is the Boolean product of the change vector with M. Recompute only those readers and propagate only changed outputs. Topological indices ensure every changed predecessor has settled before a reader runs. Inductively, an unvisited gate has unchanged inputs and a visited gate computes the fresh value. Each gate runs at most once per batch, so an empty queue is local quiescence. With r visited gates and d traversed reader edges, scheduling costs O(d + r log(r+1)) plus delta ingestion and output materialization.

Commutation and idempotence preserve truth pointwise. Interning equal terms shares their value by induction on expression depth. For the isolated five-input ascent conjunction, four binary gates are optimal. A connected fan-in-two cone with g gates and five essential inputs needs at least g+4 edges and has at most 2g. Thus g ≥ 4, attained by (Z ∧ K ∧ O) ∧ (V ∧ S). This lower bound concerns that output alone.

## Global certification

Each ticket moves once through missing → in flight → active → awaiting acknowledgment → returned. Each send creates one debt and its matching acknowledgment retires it. At every event prefix, sends minus acknowledgments equals the number in the three intermediate states. This follows by checking each transition. Zero debt alone permits an unsent root. Require every planned ticket returned, no new roots and all mandatory observations resolved. A parent cannot return early because its finish requires all child acknowledgments. Induction gives subtree completion at every parent return.

$$
C=Z\land K\land O,\qquad A=C\land V\land S,\qquad F=\mathrm{actual}\land\neg A.
$$

Z seals roots, K accounts for the full ticket population, O resolves obligations, V establishes valid observation coverage, S requires every mandatory judgment positive. In this conservative implementation every ticket carries one mandatory observed judgment. Some facts therefore imply others. Preserve separate names for diagnosis and richer host policies. A failed child can leave C true and A false. The proof assumes every causal send belongs to the frozen plan and every observation is authentic. No per-token poll of unrelated nodes occurs. The coordinator scans the plan when reporting. Partitions can prevent progress indefinitely.

For continuous inference use distinct epochs. Advance the certified frontier only across a contiguous prefix of current admitted epochs. Bound speculative positions above that frontier by the host's chosen window. A later success cannot clear an earlier missing veto. This policy is a responsibility of the inference host.

## Triple Hecate expansion and Megistus reconstruction

**T1.** Decompose admission into local truth, returned work and the evidence join. Enumerate input changes, repeated occurrences, unfinished sends, vetoes and altered revisions. Recurse from each altered signal to its readers and from each changed premise to affected ancestors. Demarcate the serialized observer from host transport and authority. Converge locally on an empty queue, globally under C, and authorize only under A.

**T2.** The Horus dispatch and receipt contracts distinguish heartbeat, consumption and evidence. The missing bridge is a feature delta supplied by the adapter. Comparing incremental and fresh execution tests that inference. A pending remote veto rules out using local silence as authorization. The synthesis keeps the circuit and causal accountant separate. No operator may remove a source obligation by sharing a gate.

**T3.** Read each row down from the promise and back from the observed counterexample. The right column identifies the check or remaining host obligation.

| ID | Falsifier | Reconstruction or boundary |
|---|---|---|
| F01 | Invalid emission | Compare actual advancement with A |
| F02 | Lost propagation | All 256 transitions of the four-input fixture |
| F03 | Unrelated gate fired | D-only change visits only its reader |
| F04 | Stale cache | Compare each transition to fresh compilation |
| F05 | Wrong reduction | Compare to independent expanded truth function |
| F06 | Premature local stop | Queue proof and topological trace |
| F07 | Outstanding descendant | Refuse parent finish |
| F08 | Lost or duplicated message | Missing ack blocks K, duplicate send conflicts |
| F09 | Hidden dependency | Host must challenge declared reads and watched absences |
| F10 | Revoked evidence reused | Invalidate a previously admitted epoch |
| F11 | Missing observation | Missing ticket blocks visibility |
| F12 | Mixed revision | Reject stale or misdirected event |
| F13 | Endless propagation | Finite DAG proof, external delivery remains conditional |
| F14 | Unrelated wait | C returns while sibling B remains in flight |
| F15 | False certificate | Exhaust all 64 truth assignments including actual advancement |

**G1 necessity** follows by flipping each essential input with the other four true. **G2 sufficiency** follows from the decoder and work invariant under their premises. **G3 discrimination** holds the count fixed while changing the recipient and preserves unrelated legal deltas. **G4 composition** binds tickets and child returns plus the separately supplied semantic join. **G5 reconstruction** requires the frozen plan, ordered observations, seal position, invalidations and independently resolved evidence. **G6 closure** rechecks changed readers, invalidates affected epochs and retains an unchanged control. Exhaustion is finite for the named fixtures. Live transport, real recipient independence and full host instrumentation remain outside that evidence.
