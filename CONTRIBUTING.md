# Contributing

Suggestions, corrections, and clearer descriptions are welcome. Use the [new resource form](https://github.com/scischema/awesome-machine-actionable-science/issues/new?template=new-resource.yml) or [correction form](https://github.com/scischema/awesome-machine-actionable-science/issues/new?template=correction.yml) without editing the repository, or submit a pull request using the [PR template](.github/pull_request_template.md).

## Suggest a resource

Include:

- Its name and an authoritative link to documentation, a specification, a released artifact, or a maintained service.
- A short explanation of its role in machine-actionable science and its scientific scope.
- A suggested thematic section and any relationship to an existing entry.
- Relevant access, licensing, release, or maintenance limitations that readers should know about.

Suitable resources include scientific schemas, reporting guidance, vocabularies, structured scientific content, protocols, research software, and supporting infrastructure. Prefer a specific reusable resource over a broad project homepage. A paper can provide evidence, but a proposal without an identifiable resource is insufficient for inclusion. Do not equate public search access with downloadable data or an open license.

## Report a correction

Use the correction form for inaccurate descriptions, broken links, duplicate entries, categorization, access information, or navigation and symbol problems. Identify the affected entry or section, explain the problem, and provide an authoritative source or reproduction details. A replacement URL or wording is helpful when known; you can report a problem without already knowing the solution.

## Branch and merge policy

Use a branch and pull request for ordinary changes. The PR and check requirements on `main` apply to non-administrators; administrators and owners are exempt. Codex may commit directly to `main` only for a specific, explicit user request, using the authorized administrator account without changing protection settings. Agents and bots must not close or merge PRs; that remains a human maintainer action.

## Edit the list

1. Add one canonical entry to the most appropriate section of [README.md](README.md), in alphabetical order. Use the existing format:

   ```markdown
   - <a id="resource-example"></a>[Resource name](https://example.org/) - One factual sentence describing what it provides and why it is useful.
   ```

2. Add one pointer to the A–Z index, including a common abbreviation where useful. Keep existing names and explicit anchors stable when correcting an entry.
3. Add a row to [curation/resource-audit.csv](curation/resource-audit.csv), preserving its columns. For a new resource, use `add` as the decision. Record primary-source evidence, what was actually checked, the check date, relevant limitations, and the same resource anchor. Do not claim capabilities or verification that the source does not establish.
4. Add one classification row to [curation/domain-function-index.csv](curation/domain-function-index.csv). Choose one primary function and the supported domain identifiers defined in [the generator](curation/build_domain_matrix.py). Explain the classification basis. Use `across` alone for a cross-disciplinary resource; use multiple specific domains only when supported by evidence.
5. Regenerate the domain/function tables, synchronize displayed resource counts and the [curation summary](curation/expansion-summary.md), and add a pointer to the quick domain guide when useful. Do not edit the generated table block directly.

Keep the pull request focused. Describe the change and its evidence; flag uncertainty rather than inventing missing details. Maintainers can help with indexing and CSV updates when a suggestion arrives through an issue.

## Descriptions and symbols

- Write concise, factual descriptions. Distinguish specifications, ontologies, populated knowledge graphs, datasets, tools, platforms, and repositories.
- Keep one description per resource. Other indexes should link to that entry rather than repeat it. Hosts and their components need separate entries only when they provide distinct reusable resources.
- Keep broad thematic headings plain. Use icons at specific subheadings to identify a domain, resource type, or measurement context; omit them when they add no distinction. Use the same domain or type symbol consistently.
- Use at most two resource-type tags from the README legend, with the legend's exact icon and label. Omit a tag when the heading already conveys that type; retain tags that explain additional roles in a mixed section. Symbols indicate context or function, not quality, endorsement, or access rights.
- Keep navigation purposeful: short local section links and return links help readers; repeating the same overview or explanatory text does not.

## Automated review

A rule-based bot checks new issues and PRs for structural consistency and information completeness, updates its feedback when submissions change, and requests PR changes for concrete failures. Fix the findings or explain an intentional exception for the maintainer. Passing checks does not establish scientific suitability or source accuracy; only the human maintainer, currently `jd-coderepos`, closes or merges PRs. The bot may provide feedback and request changes but cannot close or merge a PR. See [automated review](curation/automation.md) for scope, limitations, and manual rechecks.

## Run the checks

Python 3.10 or later is sufficient; the maintenance scripts use the standard library. Run these commands from the repository root:

```sh
python curation/build_domain_matrix.py
python curation/build_domain_matrix.py --check
python curation/check_readme.py
git -c core.whitespace=cr-at-eol diff --check
```

Preview the README on GitHub and check changed links, tables, and dropdowns. For URL changes, the optional `python curation/check_readme.py --links` command refreshes `curation/link-check.csv`; review its results before committing. A successful HTTP response establishes reachability, not scientific accuracy, licensing, or API functionality. Access challenges and network failures need human interpretation.

Contributions are included under the repository's [CC BY 4.0 license](LICENSE). Linked resources retain their own licenses and access conditions.
