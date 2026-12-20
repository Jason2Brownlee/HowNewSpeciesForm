+++
title = "Evolutionary Branching"
weight = 11
part = "III"
+++

Imagine an animal picking its way through a patch of food, passing over tiny morsels and ignoring the largest ones. It is especially good at handling prey of a particular size. Its descendants tend to be good at much the same thing, although occasionally one is better at handling slightly larger or smaller prey.

Suppose the most abundant food is of medium size. We might expect generations of selection to produce a population increasingly well adapted to eating it. But by the time that happens, medium-sized prey may be the hardest food of all to obtain. Almost everyone in the population is looking for it.

Could the very process that brings the animals to resemble one another then favour their becoming different?

## Towards the Middle {#convergence}

Let us make a model of this little world. Unlike the fish in [Chapter 10]({{< relref "10-rarity.md#sharing" >}}), our animals can vary continuously in their feeding strategy. Imagine a scale running from a preference for smaller prey to a preference for larger prey, with zero representing medium-sized prey. The numbers are arbitrary trait units, not measurements of prey size. Our unit of time is arbitrary too.

For now the animals reproduce without mating. Offspring inherit their parent's trait almost exactly, with occasional small mutations. Food renews, the animals mingle freely, and we allow their numbers to settle between the arrival of new variants.

Give the environment two properties. First, a population living entirely on medium-sized prey could sustain more individuals than one living on either smaller or larger prey. The number of animals with a particular feeding trait that the environment can sustain in the absence of other types is its *carrying capacity*. It falls smoothly as we move away from the middle. Second, two animals compete most strongly if they have the same feeding trait. Their competition diminishes as their feeding traits become more different. We assume these two relationships have smooth bell-shaped curves.

To calculate a rare newcomer’s growth, add up the competition it experiences from the established animals, weighting each by the similarity of its feeding trait. Divide that total by the newcomer’s carrying capacity and subtract the result from one. This is its net growth per individual per unit of time, using the same growth rule as in the previous chapter.

These are the ingredients of a model developed by [Dieckmann and Doebeli (1999, Methods and fig. 1)]({{< relref "bibliography.md#dieckmann-1999-branching" >}}). We will use our own illustrative numbers to see how it works.

Start with a population whose trait is −0.5, a little to the small-prey side. It settles at about 88 individuals. Now introduce a very rare mutant with a trait of −0.4. It has two advantages. Its strategy could support more individuals if it were alone, and it doesn't compete quite as strongly with the residents as they do with one another. In our model it increases at a net rate of about 0.063 per individual per unit of time. A mutant at −0.6, by contrast, declines at about 0.036 per unit of time. For that animal the saving in competition is too small to compensate for feeding further from the optimum.

In the first snapshot of [Figure 11.1](#fig-11-01), the filled circle represents the resident trait. The curve shows the net growth rate of a very rare introduction with each possible trait, against those residents at their settled abundance. It is called an *invasion fitness* curve. Above zero a rare introduction can increase; below zero it declines. The rates are initial rates, before the mutant has become numerous enough to change the competitive environment. A positive rate does not guarantee that a single mutant survives by chance, nor that it replaces the residents.

{{< diagram id="11-01" number="11.1" file="11-01-invasion.svg" alt="Three calculated invasion fitness curves with identical trait and growth axes. With a resident at minus 0.5, nearby mutants to its right grow. With a resident at zero, the solid curve rises on either side while the alternative dashed curve falls. With two coexisting residents at minus and plus 0.2, the solid curve is negative between them and positive just outside them." caption="Successive resident environments in an illustrative competition model, not a measured or simulated time series. Circles mark the established traits at zero net growth; each curve tests rare introductions. In B the dashed line changes only the width of competition. In C both resident types are at their mixed equilibrium. All panels use the same scales; a trait of zero denotes medium-prey preference. The bell curves for carrying capacity and narrow competition have standard deviations of 1 and 0.5 trait units, respectively; broad competition has a standard deviation of 2." >}}

While the residents are well to one side of the optimum, successive small mutations towards the middle can spread and replace them. The same process works in the opposite direction for a population that starts on the large-prey side. Evolution tends to bring the population towards zero.

## An Uncomfortable Optimum {#disruption}

Now let the population settle at zero. It supports 100 individuals. Almost every animal competes for much the same prey. What happens if a mutant appears with a trait of +0.2?

If it were alone, this new strategy could support only about 98 individuals. It has moved away from the best food. But each of the 100 residents now counts as only about 0.923 of a competitor to the mutant. It experiences the equivalent of about 92 competitors, fewer than the 98 it could sustain. It increases. A mutant at −0.2 has exactly the same advantage. The solid curve in the middle panel of the figure shows this result: the residents are at a local minimum of invasion fitness.

Something subtle has happened. When the population was to the left, a small change to the right was favoured. When it was to the right, a small change to the left was favoured. At the middle there is no preferred direction for tiny changes, yet changes in *either* direction can be advantageous. The trait that attracts evolution is not necessarily the one that resists invasion once the population occupies it.

The reason is that the curve of invasion fitness changes whenever the residents change. The food environment still has one carrying-capacity peak. The two directions of advantage arise from competition among the consumers themselves.

## The Two Paths {#branching}

As a variant increases, its members begin to compete with one another. They need not drive out the original type; a rare original type can have a competitive advantage in a population dominated by the variant.

Suppose the population eventually comes to contain two variants, −0.2 and +0.2. They compete strongly with members of their own type and less strongly with each other. Introduce either one at low abundance into a settled population of the other, and its numbers increase. As in the previous chapter, they can coexist. In this particular model they settle at about 57 individuals of each type.

Now repeat the invasion test. The bottom panel of Figure 11.1 is calculated for this mixture, rather than for a population at zero. An intermediate strategy faces competition from both established types and declines when rare. A slight further change away from the middle, however, lets an animal escape some of that competition. If the new variants spread and replace their nearby predecessors, the two established traits can move further apart. A positive invasion rate alone does not tell us which variants will eventually remain. They cannot do this indefinitely: eventually the declining food supply limits the gain from escaping competition.

This sequence of convergence, coexistence and subsequent divergence is called *evolutionary branching*. The snapshots are a possible succession of resident environments, not a prediction that the first successful mutants will have precisely those traits or that branching takes a particular number of generations. Dieckmann and Doebeli's clonal simulation shows the emergence and divergence of two clusters of inherited traits. The two specialist strategies were not supplied at the beginning; they arose during the evolution of a single population.

The competition experiment with sticklebacks in the previous chapter supports one ingredient of this explanation: crowding can contribute to poorer performance of intermediate individuals. It did not follow a population converging on a trait and then branching. Establishing that sequence in nature would require a different kind of evidence.

## When the Split Does Not Happen {#stability}

Our result depends on how much two individuals with slightly different feeding traits compete. Imagine that prey of different sizes overlap much more in their consumers' diets. In the model, broaden the competition curve fourfold without changing the carrying-capacity curve at all.

A population at zero still supports 100 individuals. A mutant at +0.2 could still support 98 on its own, but the residents now count as about 99.5 effective competitors. The mutant declines. So does its counterpart at −0.2. This is the dashed curve in the middle panel: the same central trait now resists invasion from either side. Selection still brings the population towards the middle, but instead of branching it tends to preserve the intermediate strategy.

What matters is the relationship between the two curves. In this model, branching is possible when competition falls away more rapidly with trait difference than carrying capacity falls away from its peak. A little difference then buys more relief from competition than it costs in lost feeding opportunity. If competition remains strong across a broad range of traits, the difference buys too little.

The invasion curves in Figure 11.1 ask which newcomers can increase. [Figure 11.2](#fig-11-02) asks a different question: how might the established feeding traits change over many generations if successful nearby variants spread? The same initial movement towards the middle could be followed by either divergence or persistence at the middle.

{{< diagram id="11-02" number="11.2" file="11-02-trait-histories.svg" alt="Two schematic plots show a feeding trait approaching zero over successive generations. With narrow competition it then divides into two diverging trait paths. With broad competition it remains near zero." caption="Alternative qualitative histories of established traits under the competition assumptions in Figure 11.1. The vertical axis is feeding trait, not abundance or invasion fitness; zero denotes medium-prey preference. Lines represent trait paths, not individual animals, genetic lineages or species. The timing, separation and endpoints are illustrative, not a simulation." >}}

## What If They Mate? {#mating}

Our imaginary animals have so far enjoyed a great convenience: each can pass on its feeding strategy intact to its offspring. Consider a sexual animal instead, whose feeding trait depends on several genes inherited from both parents.

Two individuals with extreme traits on opposite sides of the food optimum might leave offspring with intermediate traits. Selection can remove some of those offspring, yet the same kinds of crosses can produce more intermediates in every generation. In Dieckmann and Doebeli's simulation, five genetic positions contributed additively to the feeding trait, with two copies at each position and independent inheritance across positions. In this model, a randomly mating population remained centred on a single peak of trait values despite disruptive selection. That is a result for a particular genetic model, not a rule that sexual populations can never branch.

Now allow animals to prefer mates with feeding traits like their own. A small-prey specialist mating with another small-prey specialist is more likely to leave offspring with similar traits. The same preference for similarity works on the other side of the distribution. In some of the simulations, the preference evolved and the population split into two clusters that largely mated within themselves. But if the animals choose mates by a separate signal unrelated to feeding, the signal has to become associated with the feeding strategy for choice to help preserve the split. Recombination can undo that association, as we saw in [Chapter 7]({{< relref "07-choice.md" >}}).

There is also a difficulty for a rare specialist. Food may be plentiful precisely because few animals are like it. Where does it find a mate like itself? The original sexual simulations began with abundant genetic variation and used frequent mutation; they also did not penalise choosiness for missed reproductive opportunities. These choices affect how readily suitable combinations of traits can arise and spread. [Doebeli and Dieckmann (2005)]({{< relref "bibliography.md#doebeli-2005-adaptive" >}}) later explored limited mate searches. Their model still split under some conditions, including examples with lower mutation rates and different initial variation, but sufficiently costly choosiness could prevent the evolution of like-with-like mating.

Competition can bring two ways of making a living into existence without bringing two species into existence. Even when the feeding strategies and mating preferences have become associated, changes to the environment or the pattern of encounters might undo the separation. How durable is a split when the conditions that helped it form no longer hold?
