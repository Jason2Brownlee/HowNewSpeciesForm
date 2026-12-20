+++
title = "Becoming Incompatible"
weight = 8
part = "II"
+++

In a laboratory cross between two species of fruit fly, a female *Drosophila melanogaster* can mate with a male *Drosophila simulans*. They can produce daughters that survive. Normally, however, none of their sons survive. Change a particular gene in either parent and sons can survive too.

There is something curious about this result. Each species manages perfectly well with its own version of the gene. How can two populations, each consisting of healthy individuals, evolve in such a way that their offspring together die?

## Two Harmless Changes {#two-changes}

Imagine an ancestral population with two genes at different positions in its genome (its complete genetic material). Call the original variants a and b. Their products may be proteins involved in the same cellular process. Every individual in our simplified starting population carries two copies of each original variant: aabb.

Now separate the population. In one half, a mutation gives rise to variant A. It works in the presence of b. Perhaps it improves some aspect of the process, or perhaps it makes little difference and spreads by chance. After many generations A has replaced a throughout that population. In the other half, a different mutation, B, arises and eventually replaces b. It works in the presence of a.

Neither population has encountered the combination of A and B. Neither has had to pass through a stage of poor survival to reach its present state. Now bring the two populations back together and cross them.

{{< diagram id="08-01" number="8.1" file="08-01-incompatibility.svg" alt="An ancestral aabb population splits into AAbb and aaBB populations, whose cross produces AaBb offspring with a harmful interaction between A and B." caption="The Dobzhansky–Muller model. Each population acquires a compatible substitution independently. In this hypothetical example, with two copies of each gene, one copy of each derived variant is enough for their joint effect to be harmful." >}}

In [Figure 8.1](#fig-08-01), the offspring inherit A and b from one parent and a and B from the other. Suppose the products of A and B interfere with one another, even when the original variants are also present. The offspring now have a problem that neither of their parents had.

This is the simplest version of a *Dobzhansky–Muller incompatibility*, named after two geneticists who developed the idea. The harmful property belongs to a combination of variants, rather than to either variant in every genetic background. Our assumption about one copy of each matters. If the harmful interaction requires two copies of a derived variant, the first-generation hybrids might be healthy and fertile. For instance, if the harmful interaction requires AA together with at least one B, AaBb offspring would escape it. In a cross between two such hybrids, assuming independent assortment and ordinary inheritance, three out of sixteen offspring would be expected to carry the harmful combination.

Selection within each isolated population has no opportunity to test the combination that will arise upon reunion. Nor does it need to favour reproductive isolation for isolation to evolve.

## Rescue a Hybrid {#rescue}

In the fruit flies, Nicholas Brideau and colleagues investigated two genes involved in the death of hybrid sons: Hmr from *D. melanogaster* and Lhr from *D. simulans*. They could rescue hybrid males by disrupting either gene. When they restored normal simulans Lhr to hybrids rescued by the Lhr mutation, the lethal effect returned. When they restored it to hybrids lacking functional Hmr, the males survived. [Brideau et al. (2006, figs 1–2 and table 1)]({{< relref "bibliography.md#brideau-2006-incompatibility" >}}).

The experiment is a way of taking apart an incompatibility. Change one component, and the offspring survive; put it back, and they die, provided the other component is present. Yet there is a further twist. Flies of the pure melanogaster species expressing the simulans Lhr gene survived too. The rest of the genetic background matters. The two-gene drawing captures the logic of the interaction, not the complete machinery of death in these flies.

The experiment also tells us more about the present than the past. It identifies factors involved in hybrid lethality; it does not show the sequence of mutations by which the incompatibility originally arose. And rescuing a male from death does not establish that he can father offspring.

## A Series of Barriers {#series}

Think of all the stages that a gene must pass through to travel from one population into another. The apple maggot flies of Chapter 6 may rarely meet on the same fruit. The sticklebacks of Chapter 7 may meet but not spawn together. Even after a mating, sperm may fail to fertilise eggs. After fertilisation, offspring may die, survive poorly in either parent's habitat, or survive but be sterile. The distinction between barriers before fertilisation (*prezygotic*) and afterwards (*postzygotic*) is useful precisely because mating is not the dividing line between them.

Imagine 100 opportunities for cross-population reproduction. In an illustrative model with no losses in the corresponding within-population crosses, suppose half are lost because the individuals do not meet, half of the remaining opportunities because they do not mate, and half of the resulting offspring through poor survival. Only 12.5 surviving outcomes are expected per 100 initial opportunities, even though no individual barrier stops more than half the opportunities reaching it. Fertility and subsequent breeding could restrict exchange further.

In [Figure 8.2](#fig-08-02), notice that each barrier acts only on the opportunities that have passed the preceding barrier. Three half-effective barriers do not simply add up to complete isolation.

{{< diagram id="08-02" number="8.2" file="08-02-serial-barriers.svg" alt="Four bars decrease from 100 initial cross-population opportunities to 50 encounters, 25 matings and 12.5 surviving offspring outcomes." caption="A simplified sequence of partial reproductive barriers. Each of the three barriers removes half of the opportunities reaching it. Assume fertilisation succeeds after mating and count one possible offspring outcome per mating. The fractional final count is an expectation over repeated trials, not a fraction of an animal." >}}

The barriers need to divide the populations in compatible ways. Imagine two populations distinguished by both a mating signal and a genetic incompatibility. If the signal and the incompatible variants remain associated with their respective populations, the mating barrier restricts the production of the very hybrids whose survival is impaired. Selection against mixed genetic combinations may also help maintain the association between the two sets of traits. Recombination works in the other direction, allowing variants to cross a boundary without bringing all the other variants with them.

If the mating signal instead divides each population into two signal groups, it may do little to prevent the incompatible crosses. The alignment of barriers, sometimes called *coupling*, can be as important as their individual strengths. Alignment can arise from a shared environment or history, or evolve through selection during exchange. [Butlin and Smadja (2018, figs 1–2)]({{< relref "bibliography.md#butlin-2018-coupling" >}}).

## Avoiding a Costly Cross {#reinforcement}

Imagine two females in a contact population. One readily accepts males of either population; the other tends to accept males of her own. If hybrid offspring have poor reproductive prospects, the second female may leave more grandchildren, provided she can find an acceptable mate. If the difference in behaviour is inherited, the next generation may contain a greater proportion of discriminating females. Repeat the process and costly crosses may become rarer. This strengthening of reproductive barriers before fertilisation by selection against costly hybridisation is called *reinforcement*.

Discrimination is not invariably advantageous. A female that rejects an unsuitable male may have no further opportunity to mate. And as costly crosses become rare, the selective advantage of avoiding them diminishes. The process can weaken its own driving force.

An experiment on two other fruit fly species, *D. yakuba* and *D. santomea*, shows how selection can strengthen even a barrier operating after mating. In nature their hybrids include sterile males. Daniel Matute exposed laboratory populations of yakuba to santomea, replenishing the latter from stock and excluding hybrids from breeding at each generation. Parallel control populations contained yakuba alone. Within four generations the exposed populations had increased both behavioural and gametic isolation (the latter involving reproduction after mating but before fertilisation), unlike the controls. [Matute (2010, fig. 5)]({{< relref "bibliography.md#matute-2010-gametic" >}}).

In another experiment, Matute found that yakuba females from the natural contact region laid roughly 20–44 eggs per female over ten days after an observed santomea mating, compared with 55–78 in lines from outside contact (approximate line means). Contact females were also more likely to mate again when offered a yakuba male four days later. Their egg output shifted towards the period after this second mating. The counts do not directly establish which male fathered the later offspring, but suggest how a female might reduce the reproductive cost of an unsuitable mating without avoiding it in the first place. [Matute (2010, figs 2–4)]({{< relref "bibliography.md#matute-2010-gametic" >}}).

The laboratory selection was severe: hybrids made no contribution to subsequent generations, whereas some exchange occurs in nature. The exposed flies also experienced contact and crowding that the controls did not. The experiment therefore supports the possibility of rapid barrier strengthening under these conditions, rather than isolating the effect of hybrid cost alone. A stronger barrier in a natural contact region is consistent with reinforcement, but could also reflect a different local environment or the disappearance through fusion of less isolated populations.

In these examples a cross between populations creates an obstacle to further exchange. Could the offspring of such a cross instead find themselves compatible with one another but isolated from both parental populations? If so, hybridisation itself might be the beginning of a new lineage.
