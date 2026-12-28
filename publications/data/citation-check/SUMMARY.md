# Do the papers cited on the site say what we say they do? (A-028)

**Answer.** **Often not. In 57 of 153 places (37%) the sentence said something that the paper does not.** Every paper exists. Nearly all errors are in posts and questions of February 2026. All 57 are corrected; the posts carry a dated note.

**One error matters for the plan: how pure silicon must be.** Several pages said that cells of 20.76% were made from silicon of 99.99-99.999%. The paper used 99.9999%, with metals below 0.5 parts per million ([arXiv:2101.08019](https://arxiv.org/abs/2101.08019), full text). So nothing shows that dirtier silicon will do. New issue CI-110, new action A-092.

Checked by one session, no second reader.

| What was checked | Places | Wrong |
|---|---|---|
| Papers on arXiv cited in posts, questions and claims | 153 | **57 (37%)** |
| Entries in the literature lists behind the questions: title, authors | 203 | 21 with another title, 23 with wrong or missing authors |
| Other links | 50 | none dead; journals refuse automatic reading, one library page did not answer |

Of the 57: 22 are about another subject, 15 quote a number that is wrong or not in the paper, 10 only overstate, 10 have another finding, name or author.

**Against the rule set beforehand** (errors above 5%): far above. So all places were checked, not a sample of 50.

## The worst ones

| Said | The paper |
|---|---|
| Silicon of 99.99-99.999% gives cells of 20.76% | 99.9999% |
| Tungsten in a chip shields against neutrons | below 4 MeV only the chip with tungsten had upsets |
| Asteroid water costs $1,136 per kg | the figure is not in the paper |
| Lunar soil gives up 70-90% of its oxygen | 1.1% of the weight for ilmenite, 0.02% for highland soil |
| Adiabatic circuits save 10-100 times "in laboratory settings" | a design on paper |
| Three papers show that billions of units can be coordinated | one learns a network property, one models microscopic robots, one was tried with 200 robots |
| Two papers on the cost of making film in space | one is about sulfuric acid, one about the environment |
| Dyson ring contest: the winning solution | the second |

## Design (28 December, written after the first lookup and before the check of the sentences)

Every arXiv number was looked up at arXiv; title and authors were compared by machine. For each place on a page the sentence was read against title and abstract. Where it quoted a doubtful number the full text was searched. A place counts as wrong if the paper is about something else, says something else, does not hold the number, or is given to the wrong authors.

| What could make this wrong | |
|---|---|
| Most sentences were compared with the abstract only | a claim from deep in a paper may have been called wrong, or a wrong number missed |
| Judged by one reader | another would move some of the ten overstatements |
| Specifications and discussions by the models | not checked: they are kept as they were written |
| Numbers without a source | not checked |

**A lesson.** The check of paper 04 found the silicon error on 24 December. It was corrected nowhere else. A wrong source has to be searched for everywhere at once.

## Files

`places.csv`: all 153 places with the verdict. `literature-lists.csv`: entries whose title differed. The corrections are in the site repository, branch `content/batch-19`.
