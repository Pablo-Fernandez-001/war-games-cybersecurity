# Difficulty and professional-depth rubric

## Important: there is no universal conversion

The `D` and `T` values in this project are a **local rubric for comparing exercises**, not official certification levels or an accreditation of job competence.

- **NIST NICE** organizes work into tasks, knowledge, skills, competencies, and roles. It helps map observable outcomes; it does not automatically assign “beginner/intermediate/advanced” to a lab.
- **SFIA 9** describes autonomy, complexity, influence, and responsibility. Its Penetration Testing skill defines professional responsibility levels; completing a short exercise cannot establish a person's SFIA level.
- **CREST CRT** and **OffSec OSCP+** assess practical skills through their own evaluations. Their results and scope cannot be inferred from reading logs or converted to a generic catalog scale.

## Lab difficulty (`D`)

- **D1 — Guided:** one known operation or decision with explicit steps and criteria.
- **D2 — Applied:** bounded evidence and few alternatives; requires a justified decision.
- **D3 — Practical:** several independent steps, troubleshooting, and reproducible verification in one component.
- **D4 — Advanced:** multiple components, ambiguous evidence, constraints, and consequential decisions. It may be analysis only (`T1`) or include operation and retest (`T3`); difficulty alone does not demonstrate end-to-end performance.

## Demonstrated professional depth (`T`)

- **T0 — Exposure:** reading, recognition, or guided demonstration; does not establish performance.
- **T1 — Analytical sample:** produces a bounded conclusion or artifact; the full operation is not validated.
- **T2 — Local practice:** performs a real task in the lab and verifies positive/negative outcomes.
- **T3 — Integrated:** completes a verifiable workflow across systems/roles with traceable evidence, handoff, remediation, and independent retest. A detailed guide may make the task easy (`D1`) without reducing the depth of the workflow being documented.

`D` and `T` are separate axes. A task may be conceptually difficult without demonstrating practical operation, or straightforward but effectively executed.

## Current catalog calibration

The first 60 exercises (`00–19`) use short guides, small datasets, and fictional scenarios. Two independent agent reviews agreed that nearly all are `D1` or `D2`, `T0` or `T1`; they should not be marketed as certification, job-ready, OSCP-equivalent, or advanced practice.

Labs `20` add executable API matrices and parsers. Labs `21–24` broaden the combinations: guided integrated workflow (`D1/T3`), ambiguous evidence analysis without operation (`D4/T1`), verifiable local practice (`D3/T2`), and multi-component capstones (`D4/T3`). Labs `25–29` add multi-zone DMZ assessment, Kubernetes/IAM/AI analysis, and Red/Blue/Purple capstones (`D4/T2`, `D4/T1`, `D3/T1`, or `D4/T3`, depending on the exercise). These levels are **provisional until Docker profiles are validated and the rubric is piloted with students**. They are not certification equivalents or proof of job readiness.

Complex work does not need to be an offensive operation: D4/T1 exercises use synthetic offline evidence; DMZ D4/T2 and D4/T3 labs use only fixed local services, internal Docker networks, synthetic evidence, remediation, and retesting.

## International references

- [NIST NICE Framework — Getting Started](https://www.nist.gov/itl/applied-cybersecurity/nice/nice-framework-resource-center/getting-started)
- [SFIA 9 — Penetration testing (PENT)](https://sfia-online.org/en/sfia-9/skills/penetration-testing)
- [CREST — Registered Penetration Tester](https://www.crest-approved.org/skills-certifications-careers/crest-registered-penetration-tester/)
- [OffSec — OSCP+ Exam Guide](https://help.offsec.com/hc/en-us/articles/360040165632-OSCP-Exam-Guide)
- [HTB Academy — training paths](https://www.hackthebox.com/individuals/academy)
