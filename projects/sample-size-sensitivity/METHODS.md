# How to read the estimates

For a team with w wins in n shootouts, the observed rate is w/n. A positive strength s assigns equal prior weight to wins and losses. The adjusted rate is (w + s/2)/(n + s), the posterior mean under a binomial model with a Beta(s/2, s/2) prior. Strength zero simply returns the observed rate.

Equivalently, the estimate gives weight n/(n+s) to the observed rate and the remaining weight to 50%. At strength 10 a team with one win from one appearance moves from 100% to 54.55%. A team with ten wins from ten moves to 75%. The same observed rate carries different weight.

The detail table reports signed change in percentage points as shift_pp. The SQL summary averages absolute changes, giving each team equal weight. The two groups split at five appearances, an illustrative threshold. A missing group has a blank mean. The strength values are scenarios, not fitted parameters.

The 50% reference treats the two sides symmetrically. Opponents, eras, competition formats and shared matches are not modelled. Results illustrate sensitivity to assumptions and do not measure forecast accuracy.
