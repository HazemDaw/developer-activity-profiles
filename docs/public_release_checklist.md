# Public repository readiness

**ITMO Master's Research Project · Publication review updated 26 December 2026**

**Private academic edition.** The author approved preparation of this separate repository. Public visibility and licensing remain undecided. The [revision index](revision_map.md) records the historical edits, preserved evidence and loss of original signatures. The [Scientific Project artifact requirement](https://docs.google.com/document/d/1CRtewQmD6t4W-JMYiAtlBpj25diRKZpi-ufaj-WsRrI/edit?tab=t.0#heading=h.ltt9qk7l7f43) does not authorize disclosure of protected material.

The audits below describe the **original private repository** at their stated revisions. Branch, discussion and CI counts refer to that repository. The [release decisions](#release-decisions) apply to this academic edition.

## Publication review after PR #34

At [the reviewed merge](https://github.com/HazemDaw/developer-activity-profiles/commit/e9872b542df8ae09373c08c3ba3cce3a29bbb1f5), the current tree contained 176 files. All 85 commits reachable from the 31 visible branches were also reachable from `main`. The review covered 403 distinct file blobs, all pull request heads and commit metadata. No committed credential, personal home path or private research dataset was confirmed. The tracked data directory contained only its placeholder. The two commit addresses were no-reply aliases.

**Publication review.** Earlier revisions retain third-party contact details and other material outside the study. Editing current files or deleting a branch leaves those revisions accessible. Keep the repository private until the historical material has been reviewed for publication.

The review also covered 29 pull requests, five issues, six discussion comments and all 121 available workflow log archives. No inline review comments, submitted reviews, commit comments, artifacts or caches were listed. The screen found no further recognizable credentials, personal contact addresses, local home paths or contributor records on those surfaces. It cannot certify deleted content, indirect linkage or later changes. See the [release decisions](#release-decisions).

## Earlier audit scope and findings

The baseline was [the merge of PR #23](https://github.com/HazemDaw/developer-activity-profiles/commit/5974e6838c80df86680c36075ed0f0f5ce2ffda2). The audit fetched the project refs and confirmed a non-shallow clone. It covered **92 tracked files, 47 reachable commits, 207 distinct reachable file blobs and 93 historical filenames** at that baseline. It examined commit messages and author/committer contact patterns without publishing addresses. A second review covered the Stage 6E changes.

The local inspection enumerated `git ls-files`, `git rev-list --objects --all`, `git cat-file --batch` and Git history paths and metadata. It checked credential formats, private key headers, token assignments, URL credentials, opaque strings, personal paths, archive extensions, study row fields, contact details, private links and obsolete instructions. Findings were classified by file, without saving matched secrets. These are pattern and content checks, with no assurance about arbitrary encoded data or unreferenced objects.

| Area | Finding | Action before publication |
| --- | --- | --- |
| Credentials | No confirmed embedded token, credential or private key. Initial matches were environment lookups and a mocked credential test. Long opaque strings were associated with URLs. | Repeat secret scanning on the exact candidate and all accessible refs. Investigate any alert privately and revoke exposed credentials before release. Never paste a token into a report. |
| Study records | No private archive, JSONL, account CSV, database or binary payload was found in the baseline history. `data/.gitkeep` is the only tracked data path. Example account fields came from test fixtures. | Confirm ignore behavior and staged files again. Keep the three historical roots, backups, derived rows, candidate keys, reconstructed evidence, private plots and receipts out of Git and CI artifacts. |
| Disclosure from aggregates | Published results include small cells. Stage 6E adds repository tip revisions and one joint consistency checksum. Rare histories may still be linkable. | Review all outputs together for subtraction, linkage and equality-testing risks. Retain suppression of singleton measurements and complementary centers. Do not release the [derived candidate](derived_dataset_feasibility.md). |
| Personal material | No personal home-directory path was detected. The fixed Git for Windows trust path is a system installation path. Both distinct commit email addresses used no-reply addresses. Commit display names remain visible. | Review attribution and name consent. Review earlier revisions for information that should remain private before changing repository visibility. |
| Workflow and chronology | Obsolete initial prompts, scheduling instructions and outdated recovery status could mislead reviewers. | The working documentation now points to the current reviewer procedure. Historical decisions remain dated. Retain the agent safeguards, genuine development history, assistance disclosure and authorization trail. |
| Licensing and sourcing | No project-wide license file was found. Third-party dependencies and the six studied projects have separate terms. The literature review identifies its sources. | Determine rights in the code and text, permitted redistribution and the appropriate license with the author and institution. Review any copied excerpts, templates, logos, linked resources and third-party notices. A case's code license does not by itself resolve rights in platform metadata. |

## Stage 6E.1 release assessment

On 23 December the project was still private. The baseline for this update is the [PR #24 merge](https://github.com/HazemDaw/developer-activity-profiles/commit/3bb2610a2136bb8ffbdd9ad52cfc9f331e73bb23). Counts below describe the snapshot before this review branch was pushed.

| Surface | Inspection | Release implication |
| --- | --- | --- |
| Local history | 101 tracked files, 50 commits, 224 distinct file blobs and 102 historical paths. The local object store contained the tips of all 21 visible branches. No visible tags, releases or forks. No confirmed credential, user home path or private research archive in the scanned history. | Two distinct commit addresses used no-reply aliases. Names and aliases remain attributable. An example address in a current test belongs to an invented Git fixture. |
| Historical privacy | Earlier revisions contain information outside the scope of the study. | Obtain the affected parties' decisions on disclosure. Check link sharing with owners. Merely editing current files cannot remove earlier versions. Do not copy sensitive text into tickets. |
| Discussions | Reviewed the titles and bodies of 19 PRs and five issues through #24, plus six conversation comments. No inline review or commit comments were listed. No obvious embedded credentials, personal email addresses, home paths, study rows or attachment links were flagged by the text checks. | Academic decisions, identities, authorship, reviews and timestamps remain attributable. Confirm permission to expose the conversations. Edited or deleted versions, private shares, inaccessible attachments and the access settings of linked resources were outside this check. |
| GitHub Actions | The repository inventory listed 72 runs of one workflow, zero artifacts and zero caches. All 72 log archives were scanned in memory. The checks found no recognizable tokens, personal home paths, email addresses, private planning markers or identifiable study rows. The current workflow checks out the project, installs dependencies and runs offline tests. | [GitHub documents the exposure of workflow history and logs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility). An empty inventory today cannot exclude expired or deleted material. Recheck all new runs before publication. |

The results are a bounded screen for recognizable formats. Hidden references, external copies, unreferenced objects, masked values and indirect re-identification remain outside its assurance. A technical pass cannot grant consent.

### Licensing and attribution

**Recommendation for original software only, subject to approval.** The [MIT License](https://opensource.org/license/mit) would allow inspection, modification and reuse by reviewers and future researchers with a short copyright and permission notice requirement. Its low administrative burden suits this small Python implementation. Verify authorship, ITMO and collaborator rights, the copyright holder and the intended scope before adopting it. The project still has no license file. The recommendation grants no rights.

[ITMO's intellectual property regulation, section 10.4](https://tt.itmo.ru/media/ttc-politics/%D0%9F%D1%80%D0%B8%D0%BA%D0%B0%D0%B7%20%E2%84%96%201594-%D0%BE%D0%B4%20%D0%BE%D1%82%2029.12.2021.PDF#page=110), addresses student agreements, including third-party obligations and confidentiality. It separately discusses term papers, qualifying works and dissertations. Check the agreement governing this Research Project and any employment, funding or contributor terms before assigning rights to its software. Keep the [font notice](../figures/bitstream-vera-notice.txt) with the exported figures.

| Material | Attribution and distribution review |
| --- | --- |
| Runtime libraries | The installed metadata for NumPy 2.3.5 and SciPy 1.16.3 includes BSD terms and additional notices. Scikit-learn 1.7.2, joblib 1.5.2 and threadpoolctl 3.6.0 identify BSD three-clause terms. Keep the [pins](../pyproject.toml) and cite the software actually used. Distribute installation instructions. Bundling wheels or compiled libraries would require a separate check of all bundled licenses and notices. |
| Research material | Decide separately on the paper, figures, documentation and aggregates. Retain citations and six upstream repository attributions. Check permissions for any copied text, illustrations, templates or marks. Neither an upstream code license nor the proposed software license resolves platform data rights, account privacy or university materials. |
| Private evidence | Withhold API records, logs containing private diagnostics, reconstructed packets, private checksums and derived rows. Run a joint disclosure review across all aggregate tables before any public release. |

**Publication route.** Preserve the authoritative development repository privately. Provide controlled inspection of the original evidence if ITMO requests it. Confirm whether the mapped chronology and the supervised reproduction procedure satisfy the assessment requirements.

The [Stage 6E.1 incident](../experiments/stage6e1/README.md) remains part of the evidence. The [Stage 6E.3 reconstruction](../experiments/stage6e3/README.md) created a second protected record suitable for controlled replay. Withhold both attempts, access probes, operator logs, checksums of private files, credentials and any local paths. Retain the failed public byte check in disclosure of the results. Only the reviewed aggregate account of the campaign belongs in Git.

## AI use and academic integrity

[ITMO's AI principles for bachelor's and master's programmes](https://edu.itmo.ru/files/920) apply to projects. Sections 2.1–2.2 require disclosure in the work itself, identification of the tool and purpose, verification of material, and the ability to explain and defend the work. Section 3.1 allows course or practice rules to set additional restrictions. Section 4 covers confidentiality and assessment of independent work. Consult the [official guidance](https://edu.itmo.ru/ru/ai_standard/) and confirm the applicable course and practice instructions with the supervisor. The [project rubric](https://docs.google.com/document/d/1CRtewQmD6t4W-JMYiAtlBpj25diRKZpi-ufaj-WsRrI/edit?tab=t.0#heading=h.hu6bjrw45az0) also requires independent understanding.

**Repository disclosure.** The author used OpenAI ChatGPT for research planning, methodological discussion and interpretation. OpenAI Codex assisted with literature searches and verification, proposing and implementing procedures, writing and running tests, executing authorized analytical workflows, checking numerical results, drafting scientific documentation and preparing Git changes. Stages 6E through 6E.3 used Codex based on GPT-6, including environment preparation, validation checks, the repository audit, Git transport diagnostics, operation of the authorized reconstruction, replay, interpretation of the extra byte check and regression testing. In Stage 6F, Codex based on GPT-6 assisted with aggregate validation, visualization and table code, captions, rendering checks and documentation. Versions of earlier assistants have not been independently established. The author supplied the official topic, assignment, decisions, supervisor feedback and authorizations. The log describes what was done. It does not certify the author's independent mastery or imply that a supervisor approved every use.

Before submission, the author should verify the actual services, model identifiers and uses against available records, document any uncertainty and incorporate an accurate declaration into the submitted work. The repository declaration alone cannot replace that requirement. Check the original papers, implementation, results and interpretations personally. Be prepared to explain data exclusions, W1 fitting, paired gates, the sensitivity results and the decision to use an intermediate log-volume rule. Keep process evidence privately. Never submit protected records, credentials, personal information or confidential instructions to public AI services or publish complete chat logs as evidence.

## Required decisions and recommended safeguards

| Status | Release condition | Responsible decision |
| --- | --- | --- |
| Open university requirement | Public repository with a usable README and experiment code, full preprint and presentation. The reported submission deadline is 11 January 2027 at 23:59. | Author and supervisor confirm the hand-in route and the public artifact. The other reporting artifacts remain separate work. |
| Open assessment question | The [reproduction standard](https://docs.google.com/document/d/1CRtewQmD6t4W-JMYiAtlBpj25diRKZpi-ufaj-WsRrI/edit?tab=t.0#heading=h.haptxfhwarm0) and [scientific criteria](https://docs.google.com/document/d/1CRtewQmD6t4W-JMYiAtlBpj25diRKZpi-ufaj-WsRrI/edit?tab=t.0#heading=h.d7qxwkwglhps) require independent understanding and reproduction of the main experiments. | Ask whether controlled replay plus a public arithmetic audit is acceptable, how to handle drift and whether a separately validated pinned reconstruction is sufficient. There is no confirmed exemption. |
| Open scientific decision | Show the contribution relative to appropriate analogues and justify the scope of expertise and subjective characteristics. | Review with Sergey. Activity groups do not measure competence. |
| Open rights decision | Document ownership, third-party notices and permission to redistribute relevant material. | Select licensing only with the appropriate rights holder. [GitHub licensing guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository) distinguishes visibility from reuse permissions. Check [platform terms](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service) before any data transfer. |
| Recommended protection | Independent review of all exposed surfaces and cumulative disclosure risk. | Author and reviewer approve the exact revision and proposed distribution. If historical exposure cannot be accepted, defer publication and consult ITMO about a separately curated release with transparent provenance. Never fabricate a replacement development history. |

## Release decisions

**Keep this repository private.** Technical reproduction supports controlled review. Publication requires a separate decision on the exact material to expose.

| Decision type | Outstanding issue | Resolution and evidence |
| --- | --- | --- |
| Release blocker | Only preparation of a private copy has been authorized. | Obtain approval for the exact revision and distribution route before changing visibility. |
| Historical review | The targeted historical material was removed from this edition. Original authorship and merge messages remain attributable. | Review remaining attribution, link destinations and the [mapping](revision_map.md) before release. Private conversations and CI archives remain with the development record. |
| Release blocker | Rights and attribution for the proposed distribution remain unresolved. | Identify rights holders, review included materials and record necessary permission and notices. No license has been granted. A particular permissive license is optional. |
| Release gate for the final candidate | Review the combined disclosure surface of the chosen revision, all accessible history, conversations, new CI logs, attachments, artifacts and caches. | Confirm no raw identifiers, credentials, personal paths, protected logs, archive receipts, private links or reconstructible suppressed values are exposed. Keep diagnostics aggregate-only and retain an independent review record. |
| Academic submission requirement | AI-use declaration and independent understanding. | Verify actual use and model details. Include an accurate disclosure in the submitted work, check additional course rules and prepare to explain and defend each choice. |
| Assessment gap | The project team reproduced the numerical evidence under isolation. External review and acceptance remain open. | Agree with Sergey and ITMO on the [committee replay](reproducibility.md#committee-replay). Record the independent operator's own findings, including the byte-level limitation. No live authorization remains. |
| Optional improvements | MIT licensing of original software, citation metadata, a release tag, additional platform qualification or a packaged demonstration. | Consider after ownership review and explicit authorization. These cannot substitute for consent, release clearance or the required academic artifacts. |

## Publication sequence

For the [Stage 6F exports](figures_and_tables.md), keep the [Bitstream Vera notice](../figures/bitstream-vera-notice.txt) with the PDF figures. Review the small cells in all panels together with the existing tables. Keep individual records and suppressed group measurements private. The visualization dependencies are installed separately. No software license or visibility change follows from this work.

1. Confirm AI-use rules, attribution, rights, privacy and the acceptable verification route. Retain the original private repository as the authoritative development record.
2. Arrange an independent reviewer in a controlled environment with protected read-only inputs. Use only separately authorized validation. Record the reviewer, commands, revisions, checks and discrepancies without account rows.
3. Recheck all branches, tags, exposed GitHub surfaces and access to linked resources. Confirm the final diff contains only approved code, documentation, synthetic fixtures and reviewed aggregate results. Do not bundle the virtual environment or private evidence.
4. Only after explicit authorization, make the approved artifact publicly accessible. Check unauthenticated access, a clean installation, tests and numerical verification from a separate environment. Record any remaining dependencies honestly.

A strong release would pair accessible code and reviewed aggregates with a demonstrable independent reproduction route. Additional scientific experiments are outside this readiness review.
