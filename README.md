<p align="center">
  <a href="https://get-tau.com">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/wordmark-dark.svg">
      <img alt="Tau" src="assets/brand/wordmark-light.svg" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Tau - Cover Letter Claude Skills</h1>

<p align="center">Draft a job-specific cover letter and check its factual claims using open-source Claude skills from <a href="https://get-tau.com">Tau</a>.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#quick-start">Quick start</a> · <a href="#related-tau-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://get-tau.com"><img alt="Tau" src="https://img.shields.io/badge/Tau-6d5dfb"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-comparison.gif" width="1280" height="640" alt="A local cover letter draft traces approved sentences to sources. The audit flags a changed count and an unsupported claim. Tau separately finds and submits approved LinkedIn Easy Apply applications."></p>

| Capability | Without <a href="https://get-tau.com">Tau</a> | With <a href="https://get-tau.com">Tau</a> |
| --- | :---: | :---: |
| Assemble a cover letter from approved candidate sentences and a job brief | ✅ | ✅ |
| Audit extracted cover letter claims against approved wording and the intended job | ✅ | ✅ |
| Find matching LinkedIn Easy Apply jobs using your resume | ❌ | ✅ |
| Submit approved Easy Apply applications from your LinkedIn account | ❌ | ✅ |
| Auto-submit matching LinkedIn Easy Apply applications (Pro and Max) | ❌ | ✅ |

Use the local skills to prepare or review a cover letter. Tau separately handles matching and eligible submissions in LinkedIn Easy Apply. [Connect Tau](https://get-tau.com/pricing)

**Without the skill.** Name the target employer and role, choose one or two relevant examples and compare each claim with your approved facts. Check the employer instructions for whether and how to send a letter.

**Subscription.** Starter ($49/month) supports up to 5 applications a day and 100 a month. Pro ($99/month) supports up to 10 a day and 300 a month. Max ($199/month) supports up to 15 applications a day. You approve each application by default. Pro and Max offer optional Autopilot for matching LinkedIn Easy Apply roles within plan limits. The 5-day free trial requires a card and allows up to 5 applications a day.

**Connected source.** The local skills read supplied JSON and print Markdown. They have no API or MCP connection to Tau. The hosted Tau application workflow runs separately on your connected LinkedIn account.

## Overview

A cover letter connects relevant candidate examples to a specific employer and role. Start with the posting and approved facts. Check the actual draft for changed claims before you submit it. [Harvard Mignone Center for Career Success](https://careerservices.fas.harvard.edu/resources/hes-create-impactful-resumes-and-cover-letters/)

- [Cover Letter Draft](skills/cover-letter-draft/SKILL.md) assembles a short letter with a separate source map.
- [Cover Letter Evidence Audit](skills/cover-letter-evidence-audit/SKILL.md) checks the role, employer and factual sentences extracted from the draft.

## Quick start

### Draft a cover letter and audit two flagged claims

Run from the repository root with Python 3.9 or newer.

```sh
python3 skills/cover-letter-draft/scripts/build_letter.py examples/letter-brief.json
python3 skills/cover-letter-evidence-audit/scripts/audit_letter.py examples/letter-brief.json examples/draft-claims.json
```

The [sample letter](examples/cover-letter.md) uses two approved facts. The [audit](examples/evidence-audit.md) flags a changed training count and an unsupported 25% escalation reduction.

### Run the installed audit

Copy [the approved brief](examples/letter-brief.json) and [the draft claim list](examples/draft-claims.json) to a working folder and open Claude Code there.

> Use the cover-letter-draft skill with letter-brief.json. Return the complete Markdown draft and its evidence map.

> Use the cover-letter-evidence-audit skill with letter-brief.json and draft-claims.json. Return the complete Markdown report.

Compare with the [examples and recorded Claude Code responses](examples/README.md).

## Install

### Install from an extracted copy

Download or clone this repository. Add the repository root as a local marketplace, then install the plugin. See the [example inputs and installed runs](examples/README.md).

```sh
claude plugin marketplace add "/absolute/path/to/extracted-repository"
claude plugin install tau-cover-letter@tau-cover-letter
```

### Install from GitHub

Run these at the Claude Code prompt. The marketplace adds both skills under one plugin.

```text
/plugin marketplace add ArsenOria/tau-cover-letter-skills
/plugin install tau-cover-letter@tau-cover-letter
```

**Portable skill package.** For a client supporting individual skill uploads, zip one skill folder with this repository's LICENSE and NOTICE. Keep its SKILL.md, scripts and references together.

<details>
<summary>Update the skills</summary>

Pull the latest commit (or re-download), then refresh the marketplace and rerun the quick start to confirm the output still matches the examples.

```sh
claude plugin marketplace update tau-cover-letter
```

</details>

## Skills

| Skill | Ask Claude | What you get |
| --- | --- | --- |
| [Cover Letter Draft](skills/cover-letter-draft/SKILL.md) | Draft a cover letter for this job using my approved examples. | Cover letter body and a separate map to the source of each candidate example. |
| [Cover Letter Evidence Audit](skills/cover-letter-evidence-audit/SKILL.md) | Check the employer, role and factual claims in my draft. | Markdown audit showing exact matches, changed wording and unknown evidence IDs. |

## What to export

| Task | Report or file |
| --- | --- |
| Draft the letter | [Approved job brief and candidate sentences as UTF-8 JSON with source locators](examples/letter-brief.json) |
| Review a draft | [Draft target and extracted factual sentences as UTF-8 JSON](examples/draft-claims.json) |
| Compare claim wording | [Source notes for the approved sentences](examples/approved-notes.md) |

When starting from a letter file, provide its text to the skill and confirm the resulting sentence inventory before running the audit.

## On your own or with <a href="https://get-tau.com">Tau</a>

**Local files.** Run the draft from approved examples or inspect each factual sentence already present in an existing letter. Review every issue and compare the extracted sentence list with the full draft. Check the employer instructions before manually using the reviewed letter body.

**Tau connector.** Tau matches LinkedIn Easy Apply roles, fills forms and submits from your connected account. By default, you approve each application. Pro and Max offer optional Autopilot within plan limits and the rules you set. [Tau Easy Apply automation](https://get-tau.com/linkedin-easy-apply-automation)

### Connect <a href="https://get-tau.com">Tau</a>

1. Choose a [Tau plan](https://get-tau.com/pricing) and connect your account in Tau.
2. Provide your resume there to review matching LinkedIn Easy Apply jobs.
3. Approve an application in Tau or configure Autopilot on an eligible plan.

See the [connection guide](connector/README.md) for the separate local and hosted workflows.

## Trust

The Python scripts read supplied local files and make no network requests. Keep private candidate facts out of public issues and examples. **LinkedIn disallows software that automates site activity. Using Tau involves automation and carries a risk that LinkedIn may restrict your account.** [LinkedIn Help](https://www.linkedin.com/help/linkedin/answer/a1341543)

See the [security policy](.github/SECURITY.md).

## Limits

The auditor compares supplied claim strings with approved wording and requires a separate claim inventory. A literal match means the text agrees with the supplied brief. Check the actual source for accuracy and the complete letter for claims missed during extraction. Review employer-specific cover letter instructions independently.

## FAQ

<details>
<summary>How do I write a cover letter for a specific job?</summary>

Confirm the title and employer from the posting, state why the role interests you and choose one or two examples you can substantiate.

</details>

<details>
<summary>What can I use as evidence in a cover letter?</summary>

Use candidate-approved sentences tied to source notes, work samples or resume lines. Confirm the scope, timeframe and result before including a number.

</details>

<details>
<summary>How can I check an AI-generated cover letter?</summary>

Extract every factual sentence and give each its approved evidence ID where available. Review unmatched sentences, changed quantities and employer or title mismatches against the original documents.

</details>

<details>
<summary>Should I include the evidence map with my cover letter?</summary>

Use the evidence map as a private review aid. Review the letter body and send it yourself according to the employer instructions.

</details>

<details>
<summary>How do the local skills fit with Tau?</summary>

Use the local tools for your cover letter. Tau separately applies through LinkedIn Easy Apply from your connected account. LinkedIn disallows site automation, so using Tau may lead to account restrictions. [Tau Easy Apply automation](https://get-tau.com/linkedin-easy-apply-automation)

</details>

## Sponsor <a href="https://get-tau.com">Tau</a>

Tau maintains these MIT-licensed skills. You can support the project by starring it or reporting a reproducible example of a missed claim or job mismatch.

## Contributing

Include a fictional brief and claim inventory, the command you ran, and expected and actual output. Read the [verification guide](tests/README.md).

[Contribution guide](.github/CONTRIBUTING.md) · [Code of conduct](.github/CODE_OF_CONDUCT.md) · [Changelog](.github/CHANGELOG.md)

## Related <a href="https://get-tau.com">Tau</a> repositories

- [Tau Tailor Resume to Job Description Skills](https://github.com/ArsenOria/tau-tailor-resume-skills) — Review resume wording against an original resume.
- [Tau LinkedIn Easy Apply Skills](https://github.com/ArsenOria/tau-linkedin-easy-apply-skills) — Organize candidate facts used for application forms.
- [Tau AI Job Match Skills](https://github.com/ArsenOria/tau-ai-job-match-skills) — Compare role requirements against candidate priorities and evidence.

## License

[MIT](LICENSE). See [NOTICE](NOTICE) for attribution and third-party notices.

---

<p align="center"><a href="https://get-tau.com">Tau</a></p>
