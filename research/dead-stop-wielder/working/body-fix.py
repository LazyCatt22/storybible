p='/home/user/storybible/research/dead-stop-wielder/2-body.md'
s=open(p).read()
R=[
("litters were born full size in number. Then more of the young died, above all with first-time mothers.","the litters had the normal number of young. Then more of them died, above all with first-time mothers."),
("I worked from abstracts and search extracts. Anything","I worked from abstracts and search extracts. Where the search did not make clear which link a figure came from, I say \"probable match\": check those before quoting them. Anything"),
("lean mass is predictable from g; only muscle, liver and heart moved. [NASA 19770012805](https://ntrs.nasa.gov/api/citations/19770012805/downloads/19770012805.pdf)","lean mass is predictable from g; only muscle, liver and heart moved. [NASA 19770012805](https://ntrs.nasa.gov/api/citations/19770012805/downloads/19770012805.pdf) (probable match)"),
("[NASA 19800057813](https://ntrs.nasa.gov/citations/19800057813). Mice","[NASA 19800057813](https://ntrs.nasa.gov/citations/19800057813) (probable match). Mice"),
("Ancient groups range from 0 to 71%, modern ones from 3 to 8%. [Merbs 2002](https://zendy.io/title/10.1002/oa.623)","[Merbs 2002](https://zendy.io/title/10.1002/oa.623). Ancient groups across the world range from 0 to 71%, modern ones from 3 to 8%. [Patagonia paper](https://ri.conicet.gov.ar/bitstreams/0973e27a-5bdc-457d-8189-0a8cd8065af1/download) (probable match)"),
("[PMC6157350](https://pmc.ncbi.nlm.nih.gov/articles/PMC6157350)","[PMC6157350](https://pmc.ncbi.nlm.nih.gov/articles/PMC6157350) (probable match)"),
("[Tibet](https://www.pubmed.gov/17948037/)","Tibet: \"Pterygium in Tibetans: a population-based study in China\""),
]
for a,b in R:
    assert s.count(a)==1,a
    s=s.replace(a,b)
open(p,'w').write(s)
