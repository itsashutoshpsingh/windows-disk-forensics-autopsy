# Windows Disk Forensics with Autopsy: Rex vs Djanko

An interactive case file for **Rex vs Djanko**, a fictional digital forensics training case. It turns my forensic report into a court bundle you can explore: a chronology, an evidence board, the method, the expert opinion, a glossary and a 2026 update.

**Live page:** https://itsashutoshpsingh.github.io/portfolio/live/windows-disk-forensics-autopsy/

![Animated walkthrough of the live page](media/demo.webp)

## How it works

```mermaid
flowchart LR
  A["Warrant executed<br/>PC seized"] --> B["E01 image<br/>12.88 GB, Windows 8.1"]
  B --> C["Hashes verified<br/>MD5 and SHA1"]
  C --> D["Autopsy ingest<br/>172,044 files"]
  D --> E["Artefacts<br/>email, browser, Dropbox,<br/>USB, ShellBags, prefetch"]
  E --> F["Timeline<br/>24 dated events"]
  F --> G["Findings<br/>4 lines of enquiry,<br/>5 further suspects"]
  G --> H["Expert opinion"]
```

## Screenshots

<p><img src="media/desktop.png" alt="Desktop view" width="70%"> <img src="media/phone.png" alt="Phone view" width="24%"></p>


> **This case is fictional.** The people, the offence and the "Misuse of Jelly Beans Act 2007" were invented for a training exercise. No real person is accused of anything. Real place names appear only because the scenario used them.


## At a glance

| What | Count | From |
|---|---|---|
| Forensic images examined | 1 (`MMX-Djanko-PC.E01`, 12.88 GB, Windows 8.1 Pro) | Table 2 |
| Artefact groups on the evidence board | 14 | Appendix A1, Figure 3 |
| Dated events on the chronology | 24 | Appendix A2, Tables 5 and 6 |
| Lines of enquiry | 4 (plus case handling) | Section 2.1 |
| Further suspects named | 5 | Table 8 |
| Scheduled drops on 16 February 2023 | 3 | Table 5 |
| Files in the image, as counted by Autopsy | 172,044 | Figure 1 |
| Glossary terms | 21 | Appendix A3 |

These numbers are generated into [`results/summary.json`](results/summary.json) by the build script.

## Key findings in the report

- **Integrity.** MD5 `608ec9b3ccb38f87aaee4770b1483c53` and SHA1 `c5d50594bc4bdeaa77cf49d0c741e67a04ec2a59` matched the acquisition record. The examination used Autopsy 4.21.0.
- **Drug distribution.** Thunderbird emails between the Suspect and Stuart Tchaikomsiva, 14 to 16 February 2023, set out prices (£75 a unit, £40 a delivery), bank details, code phrases and three drop times at the University of Warwick.
- **Planning.** A Strava screenshot shows a 3.75 mile ride around the campus on 10 February 2023, four days before first contact. Annotated campus maps were attached to emails.
- **Searches.** On 17 February 2023 between 14:00 and 14:02, Chrome history shows dark web guides and "Supplier red jelly beans Birmingham".
- **Other activity.** Emails from Denise Djanko describe a "BM" group that swapped hard disks and shared files by WeTransfer and Dropbox. She asked Reuben Beethomahler about hiding files. File hiding and TrueCrypt guides were in Downloads.
- **Further suspects.** Stuart Tchaikomsiva (highest priority), Kevin (surname unknown), Reuben Beethomahler, Brahm Ludwig and Denise Djanko.
- **Opinion.** The expert found enough evidence connecting the Suspect to distribution, and enough to warrant further investigation of other activity. The explorer reproduces the opinion as written.

## How to use the explorer

- **Chronology (B).** Tick or untick lines of enquiry. Use the zoom buttons to move from the whole case to the 16 February drops or the 17 February searches. Select any event to open its evidence: artefact, source path, tool, what it shows and the report's interpretation.
- **Evidence board (C).** Each card is one artefact group. "Show events" filters the chronology to that artefact. Name buttons open the relationship view for that person.
- **Relationship view.** Select a person, device or account. Its links light up, and each link cites the report section.
- **Method (D).** The acquisition and examination steps in order. Steps the report does not record, such as write blocking, are marked "Not stated".
- **Glossary (F).** Type to filter the 21 terms.
- Everything works with a keyboard. Press Escape to close an event.

## 2026 update

Added after the report. Each item was checked against the cited page on 1 December 2026.

1. **The Forensic Science Regulator's Code is statutory.** The Forensic Science Regulator Act 2021 was commenced in full on 2 October 2023. Version 2 of the Code came into force on 2 October 2025. Work like this falls under FSA DIG 100, which needs ISO/IEC 17025:2017 accreditation. A practitioner who has not complied must declare it in the report. *This report would add a compliance statement and say how Autopsy was validated.* Source: [GOV.UK, statutory code of practice v2](https://www.gov.uk/government/publications/forensic-science-activities-statutory-code-of-practice-version-2/forensic-science-activities-statutory-code-of-practice-version-2-accessible).
2. **Standards.** ISO/IEC 27037:2012 was confirmed in 2018. ISO/IEC 27041:2015 and 27042:2015 were confirmed in 2021 and reviewed again in 2026. ISO 21043 Parts 1, 3, 4 and 5 were published in 2025; Part 2 is the 2018 edition with a revision in draft. *This report would map its steps to ISO/IEC 27037 and keep analysis, interpretation and reporting apart.* Sources: [27037](https://www.iso.org/standard/44381.html), [27041](https://www.iso.org/standard/44405.html), [27042](https://www.iso.org/standard/44406.html), [ISO 21043 parts](https://www.iso.org/ics/07.140.html).
3. **The presumption that computers work is under review.** The Ministry of Justice ran a call for evidence from 21 January to 15 April 2025, citing the Post Office Horizon convictions. Its scope includes software, AI and algorithms. On 1 December 2026 no outcome was published. A JUSTICE briefing of 4 February 2026 backed a Lords amendment to remove the presumption; I did not verify its fate. *This report would show how tool output was checked and deal with its own inconsistencies.* Sources: [call for evidence](https://www.gov.uk/government/calls-for-evidence/use-of-evidence-generated-by-software-in-criminal-proceedings/use-of-evidence-generated-by-software-in-criminal-proceedings-call-for-evidence), [status page](https://www.gov.uk/government/calls-for-evidence/use-of-evidence-generated-by-software-in-criminal-proceedings), [JUSTICE briefing](https://cdn.prod.website-files.com/67becde70dae19a9e5ea2bc3/6996beb24447ff214b4e2439_Amendment%2061%20(Computer%20generated%20evidence)%20-%20Victims%20and%20Courts%20Bill%20-%20Briefing%20(2026).pdf).
4. **Post Office Horizon IT Inquiry.** Volume 1 of the final report was published on 8 July 2025. Source: [Inquiry reports page](https://www.postofficehorizoninquiry.org.uk/reports-and-statements).

Not included because I could not verify a source: changes in practice for encrypted and ephemeral messaging, cloud acquisition and mobile full file system extraction, and specific guidance on authenticating AI-generated media.

## Limits

- Built from the **written report only**, not the disk image. Nothing was re-analysed.
- No evidence screenshots are reused. Figures are transcribed as text and data.
- Points the report left uncertain are listed in the explorer under **Open points (H)**. The main ones:
  - The recorded acquisition date (11 March 2023) is earlier than the warrant (22 March 2023). The report does not explain it.
  - The chronology puts the Dropbox install at 11:44 on 16 February; Figure 2 shows 13:03:40.
  - The nature of the BM group's files was not determined.
  - Kevin's surname, the third drop location and the bounced email's sender are not stated.
  - No SHA-256 was recorded, and no write blocker or continuity record is described.

## Run it locally

```sh
python3 -m http.server -d docs 8000      # then open http://localhost:8000
```

Rebuild the data and run the tests:

```sh
pip install -r requirements.txt
python3 scripts/build_case.py            # transcription -> docs/data/case.json, results/summary.json
python3 -m pytest -q tests
```

## Layout

```
scripts/transcription.txt   the report, transcribed table by table, with section references
scripts/update_2026.json    the 2026 update, with sources and access dates
scripts/build_case.py       builds docs/data/case.json and results/summary.json
docs/                       the static site (no build step, no libraries, self-hosted fonts)
tests/test_case.py          chronology order, references, timestamps, hash lengths, summary numbers
```

## Licence

Code under the MIT licence. Gelasio and Carlito fonts under the SIL Open Font Licence 1.1 (see `docs/fonts`).
