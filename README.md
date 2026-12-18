<div align="center">

# 🎓 Summer 2027 Tech Internships (United States)

**A self-updating engine that reads thousands of company job boards and keeps one live list of tech internships, so you don't have to.**

[![CI](https://img.shields.io/github/actions/workflow/status/EthanChen5291/internship-alerts/ci.yml?branch=main&label=tests&style=flat-square&color=3fb950)](https://github.com/EthanChen5291/internship-alerts/actions/workflows/ci.yml)&nbsp;[![Open roles](https://img.shields.io/badge/dynamic/json?label=open%20roles&query=open_total&url=https%3A%2F%2Fethanchen5291.github.io%2Finternship-alerts%2Fapi%2Fstats.json&color=2f81f7&style=flat-square)](https://ethanchen5291.github.io/internship-alerts/)&nbsp;![Refreshed](https://img.shields.io/badge/refreshed-several%20times%20a%20day-3fb950?style=flat-square)&nbsp;[![RSS](https://img.shields.io/badge/RSS-subscribe-e67e22?style=flat-square)](https://ethanchen5291.github.io/internship-alerts/feed.xml)

### 1020 open roles (494 listed below) · 69 new this week

5,372 employers tracked · data as of Dec 18, 2026 at 23:35 UTC

_825 have a cycle the employer stated · 195 are recent postings whose cycle isn't stated (listed separately, never mixed in)._

**[🖥️ Live dashboard](https://ethanchen5291.github.io/internship-alerts/)** · **[✉️ Email alerts](https://feedrabbit.com/subscriptions/new?url=https%3A%2F%2Fraw.githubusercontent.com%2FEthanChen5291%2Finternship-alerts%2Fmain%2Fdocs%2Ffeed.xml)** · **[📡 RSS](https://ethanchen5291.github.io/internship-alerts/feed.xml)** · **[📊 CSV](https://ethanchen5291.github.io/internship-alerts/internships.csv)** · **[⚙️ JSON API](https://ethanchen5291.github.io/internship-alerts/api/jobs.json)**

</div>

> [!TIP]
> **⭐ Star this repo** to save it and come back when new roles are added.

## Start here

| If you want to… | Use |
|---|---|
| Search and filter every open role (skills, remote, sponsorship, H-1B history) and star the ones you like | **[Live dashboard](https://ethanchen5291.github.io/internship-alerts/)** |
| Get new roles in your inbox | **[Email alerts](https://feedrabbit.com/subscriptions/new?url=https%3A%2F%2Fraw.githubusercontent.com%2FEthanChen5291%2Finternship-alerts%2Fmain%2Fdocs%2Ffeed.xml)** — one click, sent by Feedrabbit (a free RSS-to-email service), unsubscribe from any email |
| Follow in an RSS reader, Slack or Discord | **[RSS feed](https://ethanchen5291.github.io/internship-alerts/feed.xml)** |
| Get a reminder before big companies open applications | **[Drop Radar calendar](https://ethanchen5291.github.io/internship-alerts/radar.ics)** (Google / Apple Calendar) |
| Track applications in a spreadsheet | **[CSV](https://ethanchen5291.github.io/internship-alerts/internships.csv)** (Excel / Google Sheets) |
| Build on the data | **[JSON API](https://ethanchen5291.github.io/internship-alerts/api/jobs.json)** · [stats](https://ethanchen5291.github.io/internship-alerts/api/stats.json) |
| Instant alerts to your own inbox, plus a resume tailored to each role | **[Run your own copy](PERSONAL_SETUP.md)** (free, about 15 minutes) |

Or just scroll: the full list is below, **newest posting on top**.

---

## What makes this different

| | |
|---|---|
| ⚙️ **An engine, not a hand-kept list** | It reads company hiring feeds directly (Greenhouse, Lever, Ashby, Workday, SmartRecruiters and more), 5,737 job boards from 5,372 employers, removes duplicates, and rebuilds this page on its own several times a day. Every link goes straight to the employer's posting. |
| 📆 **A real posted date** | Taken from the job portal itself wherever the portal states one, so newest-first actually means newest. Roles with no published date show a dash instead of a guess. |
| 🛂 **Visa info, computed** | 🇺🇸 / 🛂 flags detected automatically from every job description, plus ✓ for employers with a real H-1B track record (USCIS data — a history, not a promise). Postings that say nothing either way show as unknown rather than guessed. |
| 📅 **[Drop Radar](#drop-radar)** | When each big company usually opens applications. Estimates are labelled as estimates; only dates the engine saw itself are marked verified. |
| 🧰 **Skills and pay, extracted** | Each posting is scanned for the stack it wants (Python, C++, PyTorch, …) and the pay it states — searchable on the [dashboard](https://ethanchen5291.github.io/internship-alerts/) and included in the CSV and API. |
| 🔍 **Checkable** | Every rule is in the code, 600+ tests run on every change, and each refresh must pass an accuracy check before it publishes. [METHODOLOGY.md](METHODOLOGY.md) explains every label. |

## Scope

| | |
|---|---|
| **Roles** | Software engineering, ML / AI and data engineering, security, and quant internships and co-ops |
| **Region** | United States |
| **Cycles** | Summer 2027, plus recent postings that don't name a cycle (kept in their own section) |

## How to use

<details>
<summary><b>Reading the table — flags, dates, and the cycle split</b> (click to expand)</summary>

- Roles are grouped by cycle below - **newest posting on top, oldest at the bottom.**
- A cycle section holds only roles whose **employer stated that cycle** - in the title, or in the posting's own text. Postings that name no cycle anywhere are in *Recently posted — cycle not stated* further down, with **no cycle guessed for them**. Same quality bar, different amount of evidence.
- The **Posted** column is the date the company published the role.
- **_(3 openings)_ after a role title** = the employer has that many separate live requisitions for the same job, in the same place, for the same cycle. They're all real and each takes its own application, so they're linked individually (**Apply**, then **#2**, **#3**) instead of repeating the row. Counts still count requisitions, and the CSV export is never grouped.
- **🆁 after a company name** = **this role is remote** — the posting's own location or title says so. It marks the role on that row, not the whole company.
- **Flags after a role title:** 🇺🇸 = requires U.S. citizenship or a security clearance · 🛂 = the posting says it won't sponsor a work visa · 🆕 = spotted in the last 48 hours. Sponsorship flags are detected automatically from each job description - treat them as a strong hint and confirm on the posting.
- **✓ after a company name** = a real H-1B track record: USCIS approved 10+ petitions for that employer in FY2022–2023 (matched automatically against the official [H-1B Employer Data Hub](https://www.uscis.gov/tools/reports-and-studies/h-1b-employer-data-hub)). No ✓ doesn't mean they won't sponsor - it means we can't prove they have.
- Track your applications with [`data/internships.csv`](data/internships.csv) (opens in Excel / Google Sheets).
- Missing a company? Adding one takes a single line, see [CONTRIBUTING.md](CONTRIBUTING.md).

</details>

---

## Summer 2027  (300 employer-stated)

| Company | Role | Category | Location | Skills | Posted | Apply |
|---|---|---|---|---|---|---|
| Kira | AI Research Engineering Intern (Summer '27) 🆕 | Data & ML/AI | New York | Python, SQL, LLMs | Dec 18, 2026 | [Apply](https://jobs.ashbyhq.com/kira/d2bdaa5d-e8b1-4605-b23c-e34019611e5e) |
| Braze ✓ | Application Security Intern 🆕 | Security | New York City | Python, Java, TypeScript, JavaScript | Dec 18, 2026 | [Apply](https://job-boards.greenhouse.io/braze/jobs/8494675) |
| GM financial | Intern - Software Development Engineer 🆕 | Software | Irving, TX, United States | No skills listed | Dec 18, 2026 | [Apply](https://fa-exvu-saasfaprod1.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/261496) |
| GoFundMe ✓ | Infrastructure Security Intern (2027) 🆕 | Security | San Francisco, CA | Python, AWS, GCP, Azure | Dec 18, 2026 | [Apply](https://job-boards.greenhouse.io/gofundme/jobs/8380612) |
| Corsair | Jr. Front-End Developer Intern 🆕 | Software | Milpitas, CA, United States | TypeScript, JavaScript, React, Next.js | Dec 18, 2026 | [Apply](https://edix.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/9042) |
| Corsair | AI Innovation Intern 🆕 | Data & ML/AI | Milpitas, CA, United States | Python, JavaScript, SQL | Dec 18, 2026 | [Apply](https://edix.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/9043) |
| Corsair | AI & Automation Intern 🆕 _(2 openings)_ | Data & ML/AI | Milpitas, CA, United States | No skills listed | Dec 18, 2026 | [Apply](https://edix.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/9045) [#2](https://edix.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/9068) |
| GM financial | Intern - Data Engineer 🆕 | Data & ML/AI | Fort Worth, TX, United States | Python, Java, C++, Git | Dec 18, 2026 | [Apply](https://fa-exvu-saasfaprod1.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/261488) |
| Planet | Intern, Edge AI 🆕 | Data & ML/AI | San Francisco, CA | Python, LLMs, Computer Vision, Git | Dec 17, 2026 | [Apply](https://job-boards.greenhouse.io/planetlabs/jobs/8458821) |
| Schonfeld | 2027 Quantitative Research Intern 🆕 | Quant | Greenwich, Connecticut, United States | No skills listed | Dec 17, 2026 | [Apply](https://job-boards.greenhouse.io/schonfeld/jobs/8498386) |
| Schonfeld | 2027 Software Engineering Intern 🆕 | Software | Greenwich, Connecticut, United States | C#, SQL | Dec 17, 2026 | [Apply](https://job-boards.greenhouse.io/schonfeld/jobs/8498389) |
| Planet | Intern, Geometric Software Engineer 🆕 | Software | San Francisco, CA | Python, LLMs, AWS, GCP | Dec 17, 2026 | [Apply](https://job-boards.greenhouse.io/planetlabs/jobs/8458485) |
| Planet | Intern, Radiometry Software Engineering - Calibration & Validation 🆕 | Software | San Francisco, CA | Python, Rust, Pandas, LLMs | Dec 17, 2026 | [Apply](https://job-boards.greenhouse.io/planetlabs/jobs/8496900) |
| Nokia | Bell Labs AI-RAN Systems Intern 🆕 | Data & ML/AI | United States | Python, C++, Bash, MATLAB | Dec 17, 2026 | [Apply](https://fa-evmr-saasfaprod1.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/42891) |
| Handshake | Software Engineer Intern 🆕 | Software | San Francisco, CA | Python, TypeScript, JavaScript, Ruby | Dec 17, 2026 | [Apply](https://jobs.ashbyhq.com/handshake/6741d7db-47e5-4ccf-835c-0abb2d03d774) |
| Amazon ✓ | NLP Engineer Intern - Summer 2027, Artificial General Intelligence 🆕 | Data & ML/AI | Boston, Massachusetts, USA | Python, PyTorch, TensorFlow, scikit-learn | Dec 16, 2026 | [Apply](https://www.amazon.jobs/en/jobs/10631376/nlp-engineer-intern-summer-2027-artificial-general-intelligence) |
| Anduril | 2027 Software Engineer Intern - Connected Warfare 🆕 | Software | Washington +2 more | Python, Java, C++, Rust | Dec 16, 2026 | [Apply](https://boards.greenhouse.io/andurilindustries/jobs/5275839007?gh_jid=5275839007) |
| Figure | Developer Productivity Intern [Summer 2027] 🆕 | Software | San Jose, CA | Python, C++, Rust, LLMs | Dec 16, 2026 | [Apply](https://job-boards.greenhouse.io/figureai/jobs/4736955006) |
| Figure | Embedded Software Engineering Intern [Summer 2027] 🆕 | Software | San Jose, CA | Python, C++, Rust, Linux | Dec 16, 2026 | [Apply](https://job-boards.greenhouse.io/figureai/jobs/4736969006) |
| Smartsheet ✓ | Software Engineering Internship - Create, Onboarding & Learning Team 🆕 | Software | Bellevue, WA, USA | Python, Java, TypeScript, JavaScript | Dec 16, 2026 | [Apply](https://job-boards.greenhouse.io/smartsheetjobads/jobs/8497149) |
| Nightwing Intelligence Solutions | Software Developer Intern/Coop 🇺🇸 | Software | AL600: 600 Boulevard South +2 more | Python, C++, Linux, Git | Dec 16, 2026 | [Apply](https://nwis.wd12.myworkdayjobs.com/NW/job/AL600-600-Boulevard-South-Huntsville-AL/Software-Developer-Intern-Coop_JR102348) |
| Ralliant | AI Product Quality & Innovation Intern (Summer 2027) | Data & ML/AI | Beaverton, OR, United States | Python | Dec 15, 2026 | [Apply](https://ibwujb.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1001/job/11333) |
| AbbVie ✓ | 2027 Global Patient Safety Advanced Capabilities & AI Acceleration Intern | Data & ML/AI | North Chicago +2 more | Python, HTML/CSS | Dec 15, 2026 | [Apply](https://jobs.smartrecruiters.com/AbbVie/3743990017463056) |
| Salesforce ✓ | Summer 2027 Intern - AI Builder | Data & ML/AI | New York - New York | Python, TypeScript, JavaScript, LLMs | Dec 14, 2026 | [Apply](https://salesforce.wd12.myworkdayjobs.com/External_Career_Site/job/New-York---New-York/Summer-2027-Intern---AI-Builder_JR372300-1) |
| Skydio ✓ | Wireless Software Engineer Intern - Summer 2027 | Software | San Mateo, California, United States | Python, C++, SQL | Dec 14, 2026 | [Apply](https://jobs.ashbyhq.com/skydio/2282be30-b1b5-41d5-b0b3-d72215338639) |
| Freddie Mac | Software Engineering and Data Intern - Summer 2027 | Data & ML/AI | McLean, VA | No skills listed | Dec 14, 2026 | [Apply](https://freddiemac.wd5.myworkdayjobs.com/External/job/McLean-VA/Software-Engineering-and-Data-Intern---Summer-2027_JR17892) |
| The Clearing House | Intern, Data & AI | Data & ML/AI | New York - Lower Manhattan | LLMs, AWS | Dec 11, 2026 | [Apply](https://theclearinghouse.wd108.myworkdayjobs.com/TheClearingHouse/job/New-York---Lower-Manhattan/Intern--Data---AI_JR100251) |
| The Clearing House | Intern – Infrastructure, Windows & Unix Security Vulnerability Management | Security | North Carolina - Winston-Salem Office | Linux, Python, Bash | Dec 11, 2026 | [Apply](https://theclearinghouse.wd108.myworkdayjobs.com/TheClearingHouse/job/North-Carolina---Winston-Salem-Office/Intern---Infrastructure--Windows---Unix-Security-Vulnerability-Management_JR100254) |
| Smartsheet ✓ | Software Engineering Internship - AI Experience Team | Data & ML/AI | Bellevue, WA, USA | Python, Java, C#, TypeScript | Dec 11, 2026 | [Apply](https://job-boards.greenhouse.io/smartsheetjobads/jobs/8477285) |
| Winklevoss Capital | Software Engineering Intern | Software | New York City | No skills listed | Dec 10, 2026 | [Apply](https://jobs.ashbyhq.com/winklevosscapital/993a02c3-0169-40e9-90d9-89ab73a4ec28) |
| Samsung Research America ✓ | 2027 Summer Intern, Software Engineer, Knox Security | Security | 665 Clyde Avenue +3 more | Java, C++, Kotlin, Linux | Dec 10, 2026 | [Apply](https://job-boards.greenhouse.io/samsungresearchamericainternship/jobs/8976875002) |
| Smartsheet ✓ | Software Engineering Internship, Resource Management Team | Software | Bellevue, WA, USA | Python, Java, C#, TypeScript | Dec 10, 2026 | [Apply](https://job-boards.greenhouse.io/smartsheetjobads/jobs/8473930) |
| State of North Carolina | From Pixels to Populations: Using Computer Vision and Camera Traps to Track Mammal Reproduction Internship | Data & ML/AI | Wake County, NC | Computer Vision | Dec 10, 2026 | [Apply](https://nc.wd108.myworkdayjobs.com/NC_Careers/job/Wake-County-NC/Historical-Resources-Internship_JR-129736) |
| Goaly | Applied AI Engineer Intern — Summer 2027 | Data & ML/AI | Palo Alto, CA, USA | LLMs | Dec 09, 2026 | [Apply](https://jobs.ashbyhq.com/goaly/6839db90-003c-4d0c-811a-f1bfebca53db) |
| iCapital Network ✓ | AI - Summer 2027 Intern 🛂 | Data & ML/AI | New York, New York, United States | Python, LLMs | Dec 09, 2026 | [Apply](https://job-boards.greenhouse.io/icapitalnetwork/jobs/8958792002) |
| Samsung Research America ✓ | 2027 Summer Intern, Wireless Connectivity & AI Incubation Research | Data & ML/AI | 6105 Tennyson Pkwy +2 more | Python, Java, C++, Rust | Dec 09, 2026 | [Apply](https://job-boards.greenhouse.io/samsungresearchamericainternship/jobs/8971836002) |
| Waymo ✓ | 2027 Summer Intern, BS, Infrastructure Software Engineer, Simulation | Software | Mountain View, California, United States | Python, C++, LLMs | Dec 09, 2026 | [Apply](https://careers.withwaymo.com/jobs?gh_jid=8465430) |
| Scout AI | Embedded Software Engineer Intern (Summer 2027) | Software | Sunnyvale, CA | C++, Linux | Dec 08, 2026 | [Apply](https://jobs.ashbyhq.com/scout-ai/58cb9e6d-c026-4318-8f0f-4f34ca159292) |
| Samsung Research America ✓ | 2027 Summer Intern, ML Research Engineer (AI Agent Security) | Data & ML/AI | 665 Clyde Avenue +3 more | Python, PyTorch, LLMs | Dec 08, 2026 | [Apply](https://job-boards.greenhouse.io/samsungresearchamericainternship/jobs/8971522002) |
| Waymo ✓ | 2027 Summer Intern, BS/MS, Machine Learning Engineer | Data & ML/AI | Mountain View, California | Python, C++ | Dec 08, 2026 | [Apply](https://careers.withwaymo.com/jobs?gh_jid=8464008) |
| LinkedIn ✓ | Information Security Engineering Intern (Detection & Response), Summer 2027 | Security | Sunnyvale, CA, United States (Hybrid) | Python, Java, SQL, Bash | Dec 08, 2026 | [Apply](https://jobs.smartrecruiters.com/LinkedIn3/744000166069249) |
| Lucid Motors | Intern, IT AI Engineering, Summer 2027 | Data & ML/AI | Newark, CA | Python, Java, TypeScript, SQL | Dec 08, 2026 | [Apply](https://lucidmotors.com/careers/search/5290776007?gh_jid=5290776007) |
| Lucid Motors | Intern, AI Strategy and Governance, Summer 2027 | Data & ML/AI | Newark, CA | Python, SQL, LLMs, Tableau | Dec 08, 2026 | [Apply](https://lucidmotors.com/careers/search/5290803007?gh_jid=5290803007) |
| Lucid Motors | Intern, AI Strategy and Value Realization, Summer 2027 | Data & ML/AI | Newark, CA | Python, LLMs | Dec 08, 2026 | [Apply](https://lucidmotors.com/careers/search/5290807007?gh_jid=5290807007) |
| AbbVie ✓ | 2027 RDQA AI Tools Intern | Data & ML/AI | North Chicago +2 more | LLMs, HTML/CSS | Dec 08, 2026 | [Apply](https://jobs.smartrecruiters.com/AbbVie/3743990017319561) |
| Pinterest ✓ | Software Engineer Intern, AI Enablement (USA) 🛂 | Data & ML/AI | San Francisco, CA, US; Seattle, WA, US | Python, Java, C++, TypeScript | Dec 07, 2026 | [Apply](https://www.pinterestcareers.com/jobs/?gh_jid=8443043) |
| Duolingo ✓ | Motion Designer Thrive Intern | Other | Detroit, MI | No skills listed | Dec 07, 2026 | [Apply](https://careers.duolingo.com/jobs/8974212002?gh_jid=8974212002) |
| Duolingo ✓ | Creative Technology, Thrive Intern | Other | Pittsburgh, PA | No skills listed | Dec 07, 2026 | [Apply](https://careers.duolingo.com/jobs/8974248002?gh_jid=8974248002) |
| Duolingo ✓ | Technical Animator, Thrive Intern | Other | Pittsburgh, PA | No skills listed | Dec 07, 2026 | [Apply](https://careers.duolingo.com/jobs/8974266002?gh_jid=8974266002) |
| Vertex Pharmaceuticals ✓ | Summer 2027 Intern, Statistical Programming 🛂 | Software | Boston, MA | Python, LLMs, Azure, Git | Dec 07, 2026 | [Apply](https://vrtx.wd501.myworkdayjobs.com/vertex_intern/job/Boston-MA/Summer-2027-Intern--Statistical-Programming_REQ-31411) |
| State of North Carolina | Energy & Infrastructure Intern | Software | Wake County, NC | No skills listed | Dec 07, 2026 | [Apply](https://nc.wd108.myworkdayjobs.com/NC_Careers/job/Wake-County-NC/Energy---Infrastructure-Intern_JR-129893) |
| HeartFlow | Information Security Analyst Intern (Summer 2027) | Security | San Francisco, California | Linux | Dec 07, 2026 | [Apply](https://job-boards.greenhouse.io/heartflowinc/jobs/6279609004) |
| HeartFlow | Software Development Intern (Reporting and Visualization), Summer 2027 | Software | San Francisco, California | C++, TypeScript, JavaScript, AWS | Dec 07, 2026 | [Apply](https://job-boards.greenhouse.io/heartflowinc/jobs/6282222004) |
| iCapital Network ✓ | Platform Infrastructure - Summer 2027 Intern 🛂 | Software | New York, New York, United States | AWS, Kubernetes, Terraform, Git | Dec 07, 2026 | [Apply](https://job-boards.greenhouse.io/icapitalnetwork/jobs/8958678002) |
| Starfish Space | Software Engineering Intern 🇺🇸 | Software | Tukwila, Washington | Python, C++ | Dec 05, 2026 | [Apply](https://jobs.ashbyhq.com/starfish-space-inc/f45f0297-e21f-4c74-bf22-d8c30e72db9e) |
| Tactile Medical | Salesforce Software Engineer Intern | Software | Minneapolis, Minnesota | Python, Java, C#, JavaScript | Dec 04, 2026 | [Apply](https://job-boards.greenhouse.io/tactilemedical/jobs/4530529009) |
| Gelber Group | Infrastructure Internship (Part-Time School Year / 2027 Graduation) | Software | Chicago, IL | Linux | Dec 04, 2026 | [Apply](https://job-boards.greenhouse.io/gelbergroup/jobs/4734092006) |
| Sonatype | Software Engineer Intern - 2027 Summer 🛂 | Software | Atlanta, GA - Hybrid | Python, Java, JavaScript, SQL | Dec 03, 2026 | [Apply](https://jobs.lever.co/sonatype/304ed253-5aa5-446d-b644-491cf80d28eb) |
| Oracle | OCI Intern Conversion - Undergrad Software Engineer Full-Time  - Nashville, TN - Summer 2027 | Software | Nashville, TN, United States | Kubernetes | Dec 03, 2026 | [Apply](https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_45001/job/352642) |
| Emerson Collective | Summer Intern, XQ Institute: Education Programming | Software | Oakland, CA | No skills listed | Dec 02, 2026 | [Apply](https://jobs.lever.co/emersoncollective/0f25cff3-9909-4ed2-a01a-f4b49dd4c56e) |
| Tapestry ✓ | Data Analyst Intern | Data & ML/AI | Jacksonville +2 more | Python, SQL, Tableau | Dec 02, 2026 | [Apply](https://tapestry.wd108.myworkdayjobs.com/Tapestry_Careers/job/Jacksonville-Florida-USA-Jacksonville/Data-Analyst-Intern_JR23950) |
| GoFundMe ✓ | Software Engineer Intern, Summer 2027 | Software | San Francisco, CA | Python, Java, TypeScript, JavaScript | Dec 02, 2026 | [Apply](https://job-boards.greenhouse.io/gofundme/jobs/8380406) |
| GoFundMe ✓ | Machine Learning Engineer Intern, Summer 2027 | Data & ML/AI | San Francisco, CA | SQL, PyTorch, scikit-learn, LLMs | Dec 02, 2026 | [Apply](https://job-boards.greenhouse.io/gofundme/jobs/8438752) |
| Podium | Software Engineering Intern | Software | Lehi, Utah | Python, Java, TypeScript, JavaScript | Dec 02, 2026 | [Apply](https://job-boards.greenhouse.io/podium81/jobs/8396524) |
| Bandwidth ✓ | Data Platform Engineer Intern - Summer 2027 | Data & ML/AI | Raleigh, NC | Python, Java, SQL | Dec 01, 2026 | [Apply](https://job-boards.greenhouse.io/bandwidth/jobs/8432223) |
| Moloco ✓ | Software Engineer Intern (2027 Summer U.S.) | Software | Menlo Park +5 more | Java, C++, Rust | Dec 01, 2026 | [Apply](https://job-boards.greenhouse.io/moloco/jobs/8220100003) |
| Moloco ✓ | Machine Learning Engineer Intern (2027 Summer U.S.) | Data & ML/AI | Menlo Park +5 more | TensorFlow, GCP, Kubernetes | Dec 01, 2026 | [Apply](https://job-boards.greenhouse.io/moloco/jobs/8220103003) |
| SharkNinja | Summer 2027: AI Sharks Applied AI & Analytics Intern (May to August) | Data & ML/AI | Needham, MA, United States | Python, SQL, LLMs, AWS | Dec 01, 2026 | [Apply](https://job-boards.greenhouse.io/sharkninjaoperatingllc/jobs/4730382006) |
| Conning | Investment Data Analyst Intern (Summer 2027) | Data & ML/AI | Hartford, CT | SQL, Tableau | Nov 30, 2026 | [Apply](https://conning.wd503.myworkdayjobs.com/conningcareers/job/Hartford-CT/Investment-Data-Analyst-Intern--Summer-2027-_JR1136) |
| Honeywell | Intern Software Engineer (Summer 2027) 🇺🇸 | Software | Des Moines, IA, United States | C# | Nov 30, 2026 | [Apply](https://ibqbjb.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/158336) |
| Ralliant | Software Platform Engineering Intern (Summer 2027) 🇺🇸 | Software | Beaverton, OR, United States | Python, Java, C++, C# | Nov 30, 2026 | [Apply](https://ibwujb.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1001/job/11321) |
| Bosch ✓ | Creative Intern - AI + Automation - Summer 2027 - Diablo Tools | Data & ML/AI | Atlanta, GA, United States | Python, JavaScript, LLMs | Nov 30, 2026 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000164346496) |
| Bosch ✓ | Digital Design Intern - AI + Automation - Summer 2027 - Diablo Tools | Data & ML/AI | Atlanta, GA, United States | Python, JavaScript, LLMs | Nov 30, 2026 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000164349935) |
| Bosch ✓ | Video Production Intern - AI & Automation - Summer 2027 - Diablo Tools | Data & ML/AI | Atlanta, GA, United States | LLMs | Nov 30, 2026 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000164350259) |
| Atoms | Software Engineering Intern - 2027 Summer Term | Software | San Francisco, CA | Python, Java, C++, Kotlin | Nov 26, 2026 | [Apply](https://job-boards.greenhouse.io/cssmerge/jobs/8963704002) |
| Coinbase ✓ | Security Engineer Intern | Security | Hybrid - New York, NY | Python, LLMs, AWS, Git | Nov 25, 2026 | [Apply](https://www.coinbase.com/careers/positions/8415869?gh_jid=8415869) |
| Emerson Collective | Summer Intern, Technology: Cyber Operations | Security | Washington, D.C. | No skills listed | Nov 24, 2026 | [Apply](https://jobs.lever.co/emersoncollective/05b4d15a-6515-4600-8dbe-c20b4cce8d27) |
| General Dynamics Information Technology ✓ | GDIT Summer Internship Program - Summer 2027 AI/ML Software Development and Engineering Internship 🇺🇸 | Data & ML/AI | USA LA Bossier City | Python, SQL, PyTorch, TensorFlow | Nov 24, 2026 | [Apply](https://gdit.wd5.myworkdayjobs.com/gdit_earlytalent/job/USA-LA-Bossier-City/GDIT-Summer-Internship-Program---Summer-2027-AI-ML-Software-Development-and-Engineering-Internship_RQ233023) |
| Illumio ✓ | AI-Based Scale & Performance Test Automation Intern 🛂 | Data & ML/AI | Sunnyvale, California - HQ | Python, Ruby, LLMs, AWS | Nov 24, 2026 | [Apply](https://jobs.ashbyhq.com/illumio/78a9e57d-c213-405b-9cf3-6e68109a4ce7) |
| Bandwidth ✓ | Software Engineer Intern (Programmable Voice) - Summer 2027 | Software | Raleigh, NC | Java, AWS, Docker, Terraform | Nov 24, 2026 | [Apply](https://job-boards.greenhouse.io/bandwidth/jobs/8414426) |
| Bandwidth ✓ | Software Engineer Intern (Emergency Services) - Summer 2027 | Software | Raleigh, NC | Java, AWS | Nov 24, 2026 | [Apply](https://job-boards.greenhouse.io/bandwidth/jobs/8414430) |
| Benchling ✓ | Software Engineer, Intern (Summer 2027) | Software | San Francisco, CA | No skills listed | Nov 23, 2026 | [Apply](https://jobs.ashbyhq.com/benchling/96370d1b-d35e-446b-8e26-dce088860099) |
| SharkNinja | Summer 2027: Software Development Test Engineering Co-op(May to August) | Software | Needham, MA, United States | Python, Java, JavaScript, Node.js | Nov 23, 2026 | [Apply](https://job-boards.greenhouse.io/sharkninjaoperatingllc/jobs/4725867006) |
| Amazon ✓ | Front-End Engineer Internship – 2027 (US) | Software | Seattle, Washington, USA | Python, C#, JavaScript, React | Nov 20, 2026 | [Apply](https://www.amazon.jobs/en/jobs/10609992/front-end-engineer-internship-2027-us) |
| Biohub | AI Research Scientist Intern 🛂 | Data & ML/AI | New York +3 more | PyTorch | Nov 20, 2026 | [Apply](https://job-boards.greenhouse.io/biohub/jobs/8400682) |
| Ralliant | Software Design Engineer Intern (Summer 2027) | Software | Beaverton, OR, United States | C++, Linux | Nov 20, 2026 | [Apply](https://ibwujb.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1001/job/11154) |
| Lawrence Livermore National Laboratory (LLNL) | Computing Undergraduate Student Intern: DevOps Internship Program - Summer 2027 | Software | Livermore, CA, United States | LLMs, Kubernetes, Git | Nov 20, 2026 | [Apply](https://jobs.smartrecruiters.com/LLNL/3743990016985486) |
| LinkedIn ✓ | AI/ML Engineer Intern, Master's - Summer 2027 (Mountain View, CA) | Data & ML/AI | Mountain View +2 more | Hadoop | Nov 20, 2026 | [Apply](https://jobs.smartrecruiters.com/LinkedIn3/744000162628808) |
| MongoDB ✓ | 2027 - AI and People Transformation Intern, NYC | Data & ML/AI | New York City | AWS, GCP, Azure, MongoDB | Nov 19, 2026 | [Apply](https://www.mongodb.com/careers/job/?gh_jid=8462940) |
| Emerson Collective | Summer Intern, Technology: CRM AI Enablement | Data & ML/AI | New York, NY | No skills listed | Nov 19, 2026 | [Apply](https://jobs.lever.co/emersoncollective/1e5ff080-8cf0-44e8-99cc-5beffd70daa9) |
| Compassion International | 2027 Summer Internship - Data and Software Engineering | Data & ML/AI | USA - Global Ministry Center | No skills listed | Nov 19, 2026 | [Apply](https://compassion.wd5.myworkdayjobs.com/compassioncareers/job/USA---Global-Ministry-Center/XMLNAME-2027-Summer-Internship---Data-and-Software-Engineering_R8840) |
| Pebl | DevSecOps Intern | Other | Palo Alto, CA | AWS, GCP, Azure, Terraform | Nov 19, 2026 | [Apply](https://jobs.ashbyhq.com/pebl/10c7b7d7-835c-46a9-b107-81577ed3c4a0) |
| HeartFlow | Platform Engineering Intern (Summer 2027) | Software | San Francisco, California | Kubernetes, Docker, Linux | Nov 19, 2026 | [Apply](https://job-boards.greenhouse.io/heartflowinc/jobs/6263395004) |
| Stantec | Civil Engineering Intern - Infrastructure (Summer 2027) | Software | Charleston, SC, United States | No skills listed | Nov 19, 2026 | [Apply](https://hdhl.fa.us6.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/1008995) |
| Lawrence Livermore National Laboratory (LLNL) | Cybersecurity Undergraduate Intern - Cyber and Critical Infrastructure Summer Institute - Summer 2027 🇺🇸 | Security | Livermore, CA, United States | Python, Java, C++, MATLAB | Nov 19, 2026 | [Apply](https://jobs.smartrecruiters.com/LLNL/3743990016984696) |
| Galaxy | 2027 Site Reliability Engineer Intern-Afton, Texas | Software | Afton, Texas | No skills listed | Nov 18, 2026 | [Apply](https://job-boards.greenhouse.io/galaxydigitalservices/jobs/6265138004) |
| Anduril | 2027 Machine Learning Engineer Intern | Data & ML/AI | Santa Ana, California, United States | Python, C++, PyTorch, TensorFlow | Nov 17, 2026 | [Apply](https://boards.greenhouse.io/andurilindustries/jobs/5274037007?gh_jid=5274037007) |
| Pacific Fusion | Summer 2027 HPC/DevOps Engineering Intern | Software | San Leandro, CA | Python, Bash, AWS, Terraform | Nov 16, 2026 | [Apply](https://job-boards.greenhouse.io/pacificfusion/jobs/4505668009) |
| Cmu | AI Engineer Intern - Mission Innovation Lab (Summer 2027) 🛂 | Data & ML/AI | Pittsburgh, PA | Python, Java, C++, PyTorch | Nov 16, 2026 | [Apply](https://cmu.wd115.myworkdayjobs.com/sei/job/Pittsburgh-PA/AI-Engineer-Intern---Mission-Innovation-Lab--Summer-2027-_2025364-1) |
| Amazon ✓ | Data Center Infrastructure Engineer Intern, Summer 2027 - West Coast | Data & ML/AI | Umatilla, Oregon, USA | AWS | Nov 14, 2026 | [Apply](https://www.amazon.jobs/en/jobs/10605132/data-center-infrastructure-engineer-intern-summer-2027-west-coast) |
| ICONIQ Capital ✓ | 2027 AI Engineering Intern 🛂 | Data & ML/AI | New York, New York | Python, LLMs | Nov 13, 2026 | [Apply](https://job-boards.greenhouse.io/iconiqhandshake/jobs/8386455) |
| Reliable Robotics | Flight Software Engineer Intern (Summer 2027) | Software | Mountain View, CA | C++ | Nov 13, 2026 | [Apply](https://jobs.ashbyhq.com/reliable-robotics/cbd31c94-5a83-4d1e-8252-de67a5e594ed) |
| Rocket Companies | Data Analyst Intern - Summer 2027 | Data & ML/AI | Detroit, MI | No skills listed | Nov 13, 2026 | [Apply](https://quickenloans.wd5.myworkdayjobs.com/rocket_careers/job/Detroit-MI/Data-Analyst-Intern---Summer-2027_R-083832) |
| Lightmatter | Data & AI Platform, Intern - Summer 2027 | Data & ML/AI | Boston, MA | Python, SQL, Snowflake | Nov 12, 2026 | [Apply](https://boards.greenhouse.io/lightmatter/jobs/5474807008?gh_jid=5474807008) |
| Muon Space | Software Engineering Intern-Information Systems (Summer 2027) | Software | San Jose, CA | Python, TypeScript, JavaScript, SQL | Nov 12, 2026 | [Apply](https://job-boards.greenhouse.io/muonspace/jobs/5293973007) |
| AstraZeneca | Summer 2027 Innovation and AI Transformation Intern | Data & ML/AI | US - Boston - MA | No skills listed | Nov 12, 2026 | [Apply](https://astrazeneca.wd3.myworkdayjobs.com/Careers/job/US---Boston---MA/Summer-2027-Innovation-and-AI-Transformation-Intern_R-264282-1) |
| CACI | Embedded Software Development Intern - Summer 2027 | Software | Denver, CO, US | Python, C++, Rust, MATLAB | Nov 12, 2026 | [Apply](https://caci.wd1.myworkdayjobs.com/external/job/Denver-CO-US/Embedded-Software-Development-Intern---Summer-2027_333147) |
| Entegris ✓ | Power Platform / Copilot Studio Intern – AI - Summer Intern | Data & ML/AI | Aurora, IL | No skills listed | Nov 12, 2026 | [Apply](https://entegris.wd1.myworkdayjobs.com/entegriscareers/job/Aurora-IL/Power-Platform---Copilot-Studio-Intern---AI---Summer-Intern_REQ-15841) |
| Entegris ✓ | Embedded Software Engineering Intern | Software | Bloomington, MN | Python, C++, Git | Nov 12, 2026 | [Apply](https://entegris.wd1.myworkdayjobs.com/entegriscareers/job/Bloomington-MN/Embedded-Software-Engineering-Intern_REQ-15870) |
| Stanley Black & Decker ✓ | Intern, Data Analyst & BI, Summer 2027 🛂 | Data & ML/AI | Towson, MD, United States | Python, SQL, PostgreSQL, Tableau | Nov 12, 2026 | [Apply](https://sbdinc.wd1.myworkdayjobs.com/Stanley_Black_Decker_Career_Site/job/Towson-MD-United-States/Intern--Data-Analyst---BI--Summer-2027_REQ-1000052481) |
| American Electric Power ✓ | Cybersecurity Intern - Summer 2027 🛂 | Security | Columbus, OH | Python, Java, JavaScript, SQL | Nov 12, 2026 | [Apply](https://aep.wd1.myworkdayjobs.com/AEPCareerSite/job/Columbus-OH/Cybersecurity-Intern---Summer-2027_R21158) |
| Highmark Health ✓ | Summer 2027 Business Analysis and AI enGen Undergraduate Intern 🛂 | Data & ML/AI | Pittsburgh PA +3 more | No skills listed | Nov 12, 2026 | [Apply](https://highmarkhealth.wd1.myworkdayjobs.com/highmark/job/Pittsburgh-PA-15222-PAP-Penn-Avenue-Place/Summer-2027-Business-Analysis-and-AI-enGen-Undergraduate-Intern_J291552) |
| Johnson Controls ✓ | Computer Science/CAD Intern | Software | Waynesboro-Pennsylvania-United States o… | Python, C++, C#, SQL | Nov 12, 2026 | [Apply](https://jci.wd5.myworkdayjobs.com/JCI/job/Waynesboro-Pennsylvania-United-States-of-America/Computer-Science-CAD-Intern_WD30285046) |
| Philips | Intern - AI & Analytics Analyst - Nashville, TN - Summer 2027 | Data & ML/AI | Nashville, Tennessee, United States | No skills listed | Nov 12, 2026 | [Apply](https://philips.wd3.myworkdayjobs.com/jobs-and-careers/job/Nashville-Tennessee-United-States/Intern---AI---Analytics-Analyst---Nashville--TN---Spring-2027_593012) |
| PTC ✓ | Onshape Site Reliability Engineering Intern (Summer 2027) | Software | Boston, MA, USA | Java, Linux, MongoDB | Nov 12, 2026 | [Apply](https://ptc.wd1.myworkdayjobs.com/ptc/job/Boston-MA-USA/Onshape-Site-Reliability-Engineering-Intern--Summer-2027-_JR112926) |
| EP Wealth Advisors | Cybersecurity Intern | Security | Torrance CA | No skills listed | Nov 11, 2026 | [Apply](https://jobs.lever.co/epwealth/6f92e3ad-ab55-44bf-b2d6-395cdd4dc7a9) |
| EP Wealth Advisors | Data AI Engineering Intern | Data & ML/AI | Torrance CA | Python, SQL, LLMs, Git | Nov 11, 2026 | [Apply](https://jobs.lever.co/epwealth/b9b8ce36-70e5-495e-8ec2-f06456b5851b) |
| Martin Marietta | Intern, IS Infrastructure (Summer 2027) | Software | Raleigh, NC | No skills listed | Nov 11, 2026 | [Apply](https://martinmarietta.wd5.myworkdayjobs.com/Martin_Marietta_Careers/job/Raleigh-NC/Intern--IS-Infrastructure_JR023723) |
| GlobalFoundries | AI Processor Hardware/Software Integration Engineer Intern (Summer 2027) | Data & ML/AI | USA - Texas - Richardson | Python, C++, PyTorch, TensorFlow | Nov 11, 2026 | [Apply](https://globalfoundries.wd1.myworkdayjobs.com/External/job/USA---Texas---Richardson/AI-Processor-Hardware-Software-Integration-Engineer-Intern--Summer-2027-_JR-2604028) |
| RTX | Software Engineering Intern (Summer 2027) 🇺🇸 | Software | US-IA-CEDAR RAPIDS-143 ~ 855 35Th St NE… | Python, Java, C++, Rust | Nov 11, 2026 | [Apply](https://globalhr.wd5.myworkdayjobs.com/rec_rtx_ext_gateway/job/US-IA-CEDAR-RAPIDS-143--855-35Th-St-NE--BLDG-143/Software-Engineering-Intern--Summer-2027-_01888055) |
| Huron | Internal Audit and Risk Management - Data Analytics & AI (Summer 2027 Internship - Washington, D.C.) | Data & ML/AI | Washington DC - 1800 M Street, NW | Python, SQL, PyTorch, TensorFlow | Nov 11, 2026 | [Apply](https://huron.wd1.myworkdayjobs.com/huroncareers/job/Washington-DC---1800-M-Street-NW/Internal-Audit-and-Risk-Management---Data-Analytics---AI--Summer-2027-Internship-_JR-0017165) |
| Motorola | Software Engineering Intern - 2027 Summer Internship | Software | Schaumburg, IL | Python, C++, Docker, Linux | Nov 11, 2026 | [Apply](https://motorolasolutions.wd5.myworkdayjobs.com/Careers/job/Schaumburg-IL/Software-Engineering-Intern---2027-Summer-Internship_R70179) |
| Motorola | 2027 Summer Embedded SW Engineering Intern 🇺🇸 | Software | Schaumburg, IL | Java, C++, C#, Linux | Nov 11, 2026 | [Apply](https://motorolasolutions.wd5.myworkdayjobs.com/Careers/job/Schaumburg-IL/XMLNAME-2027-Summer-Embedded-SW-Engineering-Intern_R67741-1) |
| NVIDIA ✓ | AI Operations Intern, AI Clouds - Summer 2027 | Data & ML/AI | US, CA, Santa Clara | Python, TypeScript, JavaScript, LLMs | Nov 10, 2026 | [Apply](https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite/job/US-CA-Santa-Clara/AI-Operations-Intern--AI-Clouds---Summer-2027_JR2029119-1) |
| Skydio ✓ | Middleware Software Engineer Intern - Summer 2027 | Software | San Mateo, California, United States | Python, C++ | Nov 10, 2026 | [Apply](https://jobs.ashbyhq.com/skydio/c85af510-9fe4-4167-a914-c3ab344bef03) |
| Beli | Software Engineer Intern - Summer 2027 | Software | New York, NY | No skills listed | Nov 10, 2026 | [Apply](https://beli.breezy.hr/p/2fc40eefdc15-software-engineer-intern-summer-2027) |
| Shield AI | Summer 2027 - Software Engineer Intern _(2 openings)_ | Software | San Diego, CA, US | Python, Java, C++, JavaScript | Nov 10, 2026 | [Apply](https://jobs.ashbyhq.com/shield/db04c516-d21a-449c-8bfd-1cf830eafb5a) [#2](https://jobs.ashbyhq.com/shield/db04c516-d21a-449c-8bfd-1cf830eafb5a) |
| Minitab | Cybersecurity Intern (Summer 2027) | Security | State College +2 more | No skills listed | Nov 10, 2026 | [Apply](https://job-boards.greenhouse.io/minitab/jobs/8200356003) |
| Western Digital | Summer 2027 Intern - Software Engineering | Software | San Jose, CA, United States | Python, Java, C++, Go | Nov 10, 2026 | [Apply](https://jobs.smartrecruiters.com/WesternDigital/744000160975819) |
| Addepar ✓ | Software Engineering Intern - Summer 2027 | Software | New York, NY | Python, Java, TypeScript, React | Nov 10, 2026 | [Apply](https://job-boards.greenhouse.io/addepar1/jobs/8927531002) |
| Addepar ✓ | AI Engineering Intern - Summer 2027 | Data & ML/AI | New York, NY | Python, PyTorch, TensorFlow, LLMs | Nov 10, 2026 | [Apply](https://job-boards.greenhouse.io/addepar1/jobs/8927543002) |
| Toyota Research Institute ✓ | Human-Centered AI Research Intern, Causal Reasoning Models (Summer 2027) | Data & ML/AI | Los Altos, CA | Python, PyTorch, LLMs | Nov 10, 2026 | [Apply](https://jobs.lever.co/tri/be41a03c-460e-4ff7-b817-f012aa1c4b37) |
| General Motors ✓ | 2027 Summer Intern - Machine Learning Engineer, Embodied AI | Data & ML/AI | Sunnyvale +2 more | Python, C++, Computer Vision | Nov 10, 2026 | [Apply](https://generalmotors.wd5.myworkdayjobs.com/Careers_GM/job/Sunnyvale-California-United-States-of-America/XMLNAME-2027-Summer-Intern---Machine-Learning-Engineer--Embodied-AI_JR-202624034) |
| Motorola | Software System Technologist Intern (Summer 2027 Internship) 🛂 | Software | Allen, TX (TX139) | No skills listed | Nov 10, 2026 | [Apply](https://motorolasolutions.wd5.myworkdayjobs.com/Careers/job/Allen-TX-TX139/Software-System-Technologist-Intern--Summer-2027-Internship-_R70511) |
| Illumio ✓ | Engineering Intern, SRE 🛂 | Software | Sunnyvale, California - HQ | Python, C++, AWS, Azure | Nov 09, 2026 | [Apply](https://jobs.ashbyhq.com/illumio/2bcba5c3-c6e7-407c-92b2-73027594789e) |
| Pivotal Software ✓ | Internship, Software Engineering (Summer 2027) 🇺🇸 | Software | Palo Alto, CA | Python, C++ | Nov 09, 2026 | [Apply](https://jobs.lever.co/pivotal/3a80913d-886a-4d22-bf5e-9a011b157ec4) |
| CACI | Cyber Security Intern - Summer 2027 | Security | Sterling, VA, US | No skills listed | Nov 09, 2026 | [Apply](https://caci.wd1.myworkdayjobs.com/external/job/Sterling-VA-US/Cyber-Security-Intern---Summer-2027_334812) |
| Zoox ✓ | AI Engineering Intern, Operational Safety [Summer 2027] | Data & ML/AI | Foster City, CA | Python, SQL, LLMs, Git | Nov 07, 2026 | [Apply](https://jobs.lever.co/zoox/0168ad29-2fd8-4c91-865c-b9fff8aa30c1) |
| Notion | Software Engineering Intern, iOS (Summer 2027) | Software | New York, New York | Python, Rust, TypeScript, Swift | Nov 06, 2026 | [Apply](https://jobs.ashbyhq.com/notion/27090d0f-07d3-419b-adaa-837b5e22f947) |
| Notion | Software Engineering Intern, Full Stack (Summer 2027) | Software | San Francisco, California | TypeScript, LLMs, React | Nov 06, 2026 | [Apply](https://jobs.ashbyhq.com/notion/43ffba97-b64a-4c6a-ac13-c803253c9413) |
| Waymo ✓ | 2027 Summer Intern, BS/MS, Software Engineer, Multiverse | Software | San Francisco, California, USA | Python, C++, SQL | Nov 06, 2026 | [Apply](https://careers.withwaymo.com/jobs?gh_jid=8350832) |
| Varda Space | Site Reliability Internship - Summer 2027 🇺🇸 | Other | El Segundo, California, United States | Python, AWS, GCP, Azure | Nov 06, 2026 | [Apply](https://job-boards.greenhouse.io/vardaspace/jobs/8198267003?gh_jid=8198267003) |
| Marmon Holdings | Intern - AI Technology Solutions | Data & ML/AI | Chicago, IL | Python, Tableau | Nov 06, 2026 | [Apply](https://marmon.wd501.myworkdayjobs.com/Marmon_Careers/job/Chicago-IL/Intern---AI-Technology-Solutions_JR0000046903) |
| T-Mobile ✓ | Summer 2027 AI Strategist Internship | Data & ML/AI | Bellevue, Washington | SQL, LLMs | Nov 06, 2026 | [Apply](https://tmobile.wd1.myworkdayjobs.com/External/job/Bellevue-Washington/Summer-2027-AI-Strategist-Internship_REQ381279) |
| Galaxy | 2027 Digital Infrastructure Intern - NYC | Software | New York | Python, Rust, SQL | Nov 06, 2026 | [Apply](https://job-boards.greenhouse.io/galaxydigitalservices/jobs/6250002004) |
| Match Group ✓ | Backend Engineer Intern | Software | Palo Alto, California | Python, Java, TypeScript, Scala | Nov 06, 2026 | [Apply](https://jobs.lever.co/matchgroup/54a814d1-9a73-43d7-a266-c933ffd99ce3) |
| Match Group ✓ | Machine Learning Engineer Intern | Data & ML/AI | Palo Alto, California | Python, Java, Scala, PyTorch | Nov 06, 2026 | [Apply](https://jobs.lever.co/matchgroup/860a839a-5be3-44dc-916f-eb2e71d67d72) |
| Match Group ✓ | iOS Engineer Intern | Software | Los Angeles, California | Swift, Git | Nov 06, 2026 | [Apply](https://jobs.lever.co/matchgroup/cda906dd-c02a-4bbc-b533-1636d58958ef) |
| T-Mobile ✓ | Summer 2027 AI Engineering Internship _(3 openings)_ | Data & ML/AI | Bellevue, Washington | Python, TypeScript, JavaScript, LLMs | Nov 06, 2026 | [Apply](https://tmobile.wd1.myworkdayjobs.com/External/job/Bellevue-Washington/Summer-2027-AI-Engineering-Internship_REQ380765) [#2](https://tmobile.wd1.myworkdayjobs.com/External/job/Bellevue-Washington/Summer-2027-AI-Engineering-Internship_REQ381194) [#3](https://tmobile.wd1.myworkdayjobs.com/External/job/Bellevue-Washington/Summer-2027-AI-Engineering-Internship_REQ381198) |
| T-Mobile ✓ | Summer 2027 Software Engineer HR Data Products Internship _(2 openings)_ | Data & ML/AI | Bellevue, Washington | No skills listed | Nov 06, 2026 | [Apply](https://tmobile.wd1.myworkdayjobs.com/External/job/Bellevue-Washington/Summer-2027-Software-Engineer-HR-Data-Products-Internship_REQ380766) [#2](https://tmobile.wd1.myworkdayjobs.com/External/job/Bellevue-Washington/Summer-2027-Software-Engineer-HR-Data-Products-Internship_REQ380916) |
| Raft | DevOps Engineering Intern - Summer 2027 🇺🇸 | Software | McLean, Virginia | Python, Bash, Linux, Git | Nov 05, 2026 | [Apply](https://job-boards.greenhouse.io/raft/jobs/6239819004) |
| Raft | Full Stack Engineering Intern - Summer 2027 🇺🇸 | Software | McLean, Virginia | Python, Java, Go, TypeScript | Nov 05, 2026 | [Apply](https://job-boards.greenhouse.io/raft/jobs/6240549004) |
| Raft | AI/ML Intern - Summer 2027 🇺🇸 | Data & ML/AI | McLean, Virginia, United States | PyTorch | Nov 05, 2026 | [Apply](https://job-boards.greenhouse.io/raft/jobs/6240555004) |
| Shield AI | June 2027 Co-Op - Software Engineer Intern | Software | Dallas, TX, US | Python, Java, C++, JavaScript | Nov 05, 2026 | [Apply](https://jobs.ashbyhq.com/shield/a28e047a-ee12-452c-883b-ecd995d1b6b2) |
| NBCUniversal | NBC Sports Bay Area & California - Programming Intern - Summer 2027 🛂 | Software | San Francisco +2 more | No skills listed | Nov 05, 2026 | [Apply](https://jobs.smartrecruiters.com/NBCUniversal3/744000159947792) |
| PayPal ✓ | Machine Learning Engineer Intern - Summer 2027 🛂 | Data & ML/AI | San Jose +2 more | Python, Java, C++, TensorFlow | Nov 05, 2026 | [Apply](https://paypal.wd1.myworkdayjobs.com/jobs/job/San-Jose-California-United-States-of-America/Machine-Learning-Engineer-Intern---Summer-2027_R0138581) |
| The Federal Reserve System | 2027 Summer Internship Program - Information Security Intern 🛂 | Security | Atlanta, GA | Python, Linux | Nov 05, 2026 | [Apply](https://rb.wd5.myworkdayjobs.com/FRS/job/Atlanta-GA/XMLNAME-2027-Summer-Internship-Program---Information-Security-Intern_R-0000033910) |
| Western Alliance | Summer 2027 Internship - Dallas, TX - Platform Engineering | Software | Dallas, TX | No skills listed | Nov 05, 2026 | [Apply](https://wd5.myworkdaysite.com/recruiting/westernalliancebank/WAB/job/Dallas-TX/Summer-2027-Internship---Dallas--TX---Platform-Engineering_R14020) |
| NVIDIA ✓ | Deep Learning Scientist Intern, LLM, Multimodal and Agentic AI - Summer 2027 | Data & ML/AI | US, CA, Santa Clara | LLMs, Python, PyTorch, TensorFlow | Nov 04, 2026 | [Apply](https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite/job/US-CA-Santa-Clara/Deep-Learning-Scientist-Intern--LLM--Multimodal-and-Agentic-AI---Summer-2027_JR2027548) |
| Toyota Research Institute ✓ | Human-Centered AI Research Intern, Human Language Models | Data & ML/AI | Los Altos, CA | Python, PyTorch, LLMs | Nov 04, 2026 | [Apply](https://jobs.lever.co/tri/d4184c04-b963-489a-9a0b-91bc57d6267e) |
| Toyota Research Institute ✓ | Automated Driving Advanced Development Intern, Machine Learning Research (Explainable AI) | Data & ML/AI | Los Altos, CA | Python, PyTorch, CUDA | Nov 04, 2026 | [Apply](https://jobs.lever.co/tri/e7cc38d2-2b08-4349-b322-4d56cac9fb1b) |
| Bose ✓ | DSP/ML Research Engineer Intern / Summer 2027 | Data & ML/AI | US, MA - Framingham | Python, C++, Bash, MATLAB | Nov 04, 2026 | [Apply](https://boseallaboutme.wd503.myworkdayjobs.com/Bose_Careers/job/US-MA---Framingham/DSP-ML-Research-Engineer-Intern---Summer-2027_R29371) |
| CACI | Software Engineering Co-op/Intern - Summer 2027 | Software | Rochester, NY, US | Python, C++, C#, Linux | Nov 04, 2026 | [Apply](https://caci.wd1.myworkdayjobs.com/external/job/Rochester-NY-US/Software-Engineering-Co-op-Intern---Spring-2027_334160) |
| Centene 🆁 | AI Business Strategy Intern (Undergraduate Summer 2027) | Data & ML/AI | Remote-MO | No skills listed | Nov 04, 2026 | [Apply](https://centene.wd5.myworkdayjobs.com/Centene_External/job/Remote-MO/AI-Business-Strategy-Intern--Undergraduate-Summer-2027-_1667703-1) |
| Saab | Co-Op, Information Security (Spring - Summer 2027) 🇺🇸 | Security | East Syracuse, NY (Collamer) | Linux | Nov 04, 2026 | [Apply](https://saabusa.wd1.myworkdayjobs.com/saab_careers/job/East-Syracuse-NY-Collamer/Co-Op--Information-Security--Spring---Summer-2027-_R-03409-1) |
| Smith+Nephew ✓ | Intern AI Engineer R&D | Data & ML/AI | Andover, MA | Python, PyTorch, TensorFlow, Computer Vision | Nov 04, 2026 | [Apply](https://smithnephew.wd5.myworkdayjobs.com/External/job/Andover-MA/Intern-AI-Engineer-R-D_R92966) |
| Lawrence Livermore National Laboratory (LLNL) | Critical Infrastructure Analysis Undergraduate Intern - Cyber and Critical Infrastructure Summer Institute - Summer 2027 🇺🇸 | Security | Livermore, CA, United States | No skills listed | Nov 04, 2026 | [Apply](https://jobs.smartrecruiters.com/LLNL/3743990016610426) |
| TruStage | IT - Innovation & AI Technology Internship (Hybrid) | Data & ML/AI | Madison, WI | Python, JavaScript, SQL, LLMs | Nov 03, 2026 | [Apply](https://trustage.wd1.myworkdayjobs.com/TruStage/job/Madison-WI/IT---Innovation---AI-Technology-Internship--Hybrid-_R-012293) |
| AstraZeneca | US Medical Affairs, AI & Knowledge Experience Intern | Data & ML/AI | US - Gaithersburg - MD | LLMs | Nov 03, 2026 | [Apply](https://astrazeneca.wd3.myworkdayjobs.com/Careers/job/US---Gaithersburg---MD/US-Medical-Affairs--AI---Knowledge-Experience-Intern_R-263260) |
| Mosaic | Artificial Intelligence Co-Op/Intern - Summer 2027 | Data & ML/AI | US - Tampa, FL (Lithia area) | Python, PyTorch, TensorFlow, scikit-learn | Nov 03, 2026 | [Apply](https://mosaic.wd5.myworkdayjobs.com/mosaic/job/US---Tampa-FL-Lithia-area/Artificial-Intelligence-Co-Op-Intern---Summer-2027_65420) |
| KLA ✓ | Software Engineering Intern | Software | Austin, TX | C# | Nov 02, 2026 | [Apply](https://kla.wd1.myworkdayjobs.com/Search/job/Austin-TX/Software-Engineering-Intern_2642004-1) |
| Zebra Technologies ✓ | 2027 Summer Internship (US) - AI 🛂 | Data & ML/AI | Lincolnshire, Illinois | Python, LLMs, HTML/CSS, Git | Nov 02, 2026 | [Apply](https://zebra.wd501.myworkdayjobs.com/Zebra_careers/job/Lincolnshire-Illinois/XMLNAME-2027-Summer-Internship--US----AI_JR103639) |
| Applied Materials ✓ | Summer 2027 Software Engineer Intern- Bachelor's/Master's (Santa Clara, CA) | Software | Santa Clara,CA | Python, C++ | Nov 02, 2026 | [Apply](https://amat.wd1.myworkdayjobs.com/External/job/Santa-ClaraCA/Summer-2027-Software-Engineer-Intern--Bachelor-s-Master-s--Santa-Clara--CA-_R2630003) |
| Sierra Nevada Corporation | DevOps Engineer Intern (Summer 2027) 🇺🇸 | Software | Southern Pines, NC | Python, Java, C++, C# | Nov 02, 2026 | [Apply](https://snc.wd1.myworkdayjobs.com/snc_external_career_site/job/Southern-Pines-NC/DevOps-Engineer-Intern--Summer-2027-_R0031238-1) |
| Sierra Nevada Corporation | Software Engineer Intern (Summer 2027) 🇺🇸 _(2 openings)_ | Software | Southern Pines, NC | Java, C#, TypeScript, JavaScript | Nov 02, 2026 | [Apply](https://snc.wd1.myworkdayjobs.com/snc_external_career_site/job/Southern-Pines-NC/Software-Engineer-Intern--Summer-2027-_R0031229) [#2](https://snc.wd1.myworkdayjobs.com/snc_external_career_site/job/Southern-Pines-NC/Software-Engineer-Intern--Summer-2027-_R0031230) |
| Zebra Technologies ✓ | 2027 Summer Internship (US) - Software/AI Engineer (Handheld Mobile Computers) 🛂 | Data & ML/AI | Holtsville, New York | Python, Java, C++, Kotlin | Nov 02, 2026 | [Apply](https://zebra.wd501.myworkdayjobs.com/Zebra_careers/job/Holtsville-New-York/XMLNAME-2027-Summer-Internship--US----Software-AI-Engineer--Handheld-Mobile-Computers-_JR103632) |
| Tevora | Cybersecurity Internship Summer 2027 - Systems and Organizations Controls (SOC) | Security | Irvine, CA | No skills listed | Oct 31, 2026 | [Apply](https://jobs.lever.co/tevora/4e3b7ae3-cb18-4c76-815c-0014e3c7598c) |
| Tevora | Cybersecurity Internship Summer 2027 - Threat | Security | Irvine, CA | No skills listed | Oct 31, 2026 | [Apply](https://jobs.lever.co/tevora/5acd8859-ba7f-4996-9503-13a231376758) |
| Tevora | Cybersecurity Internship Summer 2027 - International Organization for Standardization (ISO) | Security | Irvine, CA | No skills listed | Oct 31, 2026 | [Apply](https://jobs.lever.co/tevora/648630ae-0dce-4b80-af2b-911c2c8f159c) |
| NVIDIA ✓ | Compiler Software Engineering Intern - Summer 2027 | Software | US, WA, Redmond | C++, CUDA | Oct 30, 2026 | [Apply](https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite/job/US-WA-Redmond/Compiler-Software-Engineering-Intern---Summer-2027_JR2028607) |
| Stripe ✓ | Master's Machine Learning Engineer, Intern | Data & ML/AI | San Francisco, New York City, Seattle | Python, Scala, scikit-learn, Pandas | Oct 30, 2026 | [Apply](https://stripe.com/jobs/search?gh_jid=8333074) |
| Zoox ✓ | Software Engineer Intern, Software Platforms & Product [Summer 2027] | Software | Foster City, CA | Java, C++, Swift, Kotlin | Oct 30, 2026 | [Apply](https://jobs.lever.co/zoox/88f6cb68-1534-44af-80db-10e43c203520) |
| Zoox ✓ | Software Engineer Intern, Software Systems [Summer 2027] | Software | Foster City, CA | Python, C++, Git | Oct 30, 2026 | [Apply](https://jobs.lever.co/zoox/8b32157b-ab44-4078-85ea-1d8d7b747a20) |
| Garda Capital Partners | Infrastructure Engineer Intern | Software | Wayzata, Minnesota, United States | Python, AWS, Azure, Terraform | Oct 30, 2026 | [Apply](https://job-boards.greenhouse.io/gardacp/jobs/6239821004) |
| Molina Healthcare ✓ 🆁 | Cybersecurity Internship (Remote) – Summer 2027 (Undergraduate) | Security | United States | Azure | Oct 30, 2026 | [Apply](https://hckd.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/2040172) |
| General Motors ✓ | 2027 Summer Intern – Research and Development – Vehicle Aerodynamics and Machine Learning | Data & ML/AI | Warren +2 more | Python, C++, MATLAB, PyTorch | Oct 30, 2026 | [Apply](https://generalmotors.wd5.myworkdayjobs.com/Careers_GM/job/Warren-Michigan-United-States-of-America/XMLNAME-2027-Summer-Intern---Research-and-Development---Vehicle-Aerodynamics-and-Machine-Learning_JR-202622746) |
| Centene 🆁 | AI Engineer Intern (Undergraduate - Summer 2027) | Data & ML/AI | Remote-MO | LLMs, AWS, Git | Oct 29, 2026 | [Apply](https://centene.wd5.myworkdayjobs.com/Centene_External/job/Remote-MO/AI-Engineer-Intern--Undergraduate---Summer-2027-_1667739) |
| Centene 🆁 | Portfolio Data Analyst Intern (Undergraduate - Summer 2027) | Data & ML/AI | Remote-MO | No skills listed | Oct 29, 2026 | [Apply](https://centene.wd5.myworkdayjobs.com/Centene_External/job/Remote-MO/Portfolio-Data-Analyst-Intern--Undergraduate---Summer-2027-_1667733-1) |
| General Motors ✓ | 2027 Summer Intern - AI/ML Engineer - Autonomous Vehicles | Data & ML/AI | Sunnyvale +2 more | Python, Go, GCP, Kubernetes | Oct 29, 2026 | [Apply](https://generalmotors.wd5.myworkdayjobs.com/Careers_GM/job/Sunnyvale-California-United-States-of-America/XMLNAME-2027-Summer-Intern---AI-ML-Engineer---Autonomous-Vehicles_JR-202623439) |
| Great American Insurance Company ✓ | Content Publishing Developer Intern - Summer 2027 | Software | Cincinnati, OH (USA) | Java, SQL | Oct 29, 2026 | [Apply](https://gaig.wd1.myworkdayjobs.com/GAIG_External/job/Cincinnati-OH-USA/Content-Publishing-Developer-Intern---Summer-2027_R9813) |
| Great American Insurance Company ✓ | DevOps Developer Intern - Summer 2027 | Software | Cincinnati, OH (USA) | Python, Java, Kotlin | Oct 29, 2026 | [Apply](https://gaig.wd1.myworkdayjobs.com/GAIG_External/job/Cincinnati-OH-USA/DevOps-Developer-Intern---Summer-2027_R9826) |
| Great American Insurance Company ✓ | Extreme Programming Engineer Intern - Summer 2027 | Software | Cincinnati, OH (USA) | C#, Vue, .NET | Oct 29, 2026 | [Apply](https://gaig.wd1.myworkdayjobs.com/GAIG_External/job/Cincinnati-OH-USA/Extreme-Programming-Engineer-Intern---Summer-2027_R9821) |
| Clean Harbors | Software & Field Technology Intern IS / Summer 2027 | Software | Deer Park, TX, United States | No skills listed | Oct 28, 2026 | [Apply](https://epyc.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1001/job/167672) |
| Infleqtion | Summer 2027 Internship - Quantum Software (QSW) | Software | Chicago, Illinois, United States | Python, C++, React, HTML/CSS | Oct 28, 2026 | [Apply](https://apply.workable.com/coldquanta/j/EB77DE8198/) |
| Stantec | Civil Engineering Intern - Infrastructure (Summer 2027) | Software | Naples, FL, United States | No skills listed | Oct 27, 2026 | [Apply](https://hdhl.fa.us6.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/1008448) |
| Stantec | Civil Engineering Intern - Infrastructure (Summer 2027) | Software | Fort Myers, FL, United States | No skills listed | Oct 27, 2026 | [Apply](https://hdhl.fa.us6.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/1008446) |
| Visa | Business Strategy Intern, Data and AI Team - Summer 2027 🛂 | Data & ML/AI | US - Foster City, CA | LLMs | Oct 27, 2026 | [Apply](https://visa.wd5.myworkdayjobs.com/Visa/job/US---Foster-City-CA/Business-Strategy-Intern--Data-and-AI-Team---Summer-2027_REF089884W-2) |
| Skydio ✓ | Autonomy Engineer Intern, Autonomy Infrastructure, Systems and Tools, 2027 (HQ) | Software | San Mateo, California, United States | Python, C++, TypeScript, Computer Vision | Oct 26, 2026 | [Apply](https://jobs.ashbyhq.com/skydio/ec82eb16-a5b4-46e7-827a-326b33d7d2cb) |
| Highmark Health ✓ | Summer 2027 Cyber Risk Management Analyst Undergraduate Intern 🛂 | Security | Camp Hill PA +2 more | No skills listed | Oct 26, 2026 | [Apply](https://highmarkhealth.wd1.myworkdayjobs.com/highmark/job/Camp-Hill-PA-17011-Center-Street-Building-1B/Summer-2027-Cyber-Risk-Management-Analyst-Undergraduate-Intern_J286841) |
| Booz Allen | University - 2027 Summer Games Software Developer Intern - Albuquerque, NM 🇺🇸 | Software | Albuquerque, NM | Python, Java, C++, JavaScript | Oct 26, 2026 | [Apply](https://bah.wd1.myworkdayjobs.com/bah_jobs/job/Albuquerque-NM/University---2027-Summer-Games-Software-Developer-Intern---Albuquerque--NM_R0252335) |
| Booz Allen | University - 2027 Summer Games Software Developer Intern - Dayton, OH 🇺🇸 | Software | Dayton, OH | Python, Java, C++, JavaScript | Oct 26, 2026 | [Apply](https://bah.wd1.myworkdayjobs.com/bah_jobs/job/Dayton-OH/University---2027-Summer-Games-Software-Developer-Intern---Dayton--OH_R0252345) |
| Booz Allen | University - 2027 Summer Games Software Developer Intern - Royal Oaks, MI 🇺🇸 | Software | Detroit, MI | Python, Java, C++, JavaScript | Oct 26, 2026 | [Apply](https://bah.wd1.myworkdayjobs.com/bah_jobs/job/Detroit-MI/University---2027-Summer-Games-Software-Developer-Intern---Royal-Oaks--MI_R0252340) |
| Cohesity ✓ | Software Engineering Intern (Summer 2027) | Software | Santa Clara, CA - USA (Office) | Python, Java, C++, PyTorch | Oct 26, 2026 | [Apply](https://cohesity.wd5.myworkdayjobs.com/Cohesity_Careers/job/Santa-Clara-CA---USA-Office/Software-Engineering-Intern--Summer-2027-_R04791-2) |
| Highmark Health ✓ | Summer 2027 Software Engineer enGen Undergraduate Intern 🛂 _(2 openings)_ | Software | PA, Working at Home - Pennsylvania | No skills listed | Oct 26, 2026 | [Apply](https://highmarkhealth.wd1.myworkdayjobs.com/highmark/job/PA-Working-at-Home---Pennsylvania/Summer-2027-Software-Engineer-enGen-Undergraduate-Intern_J289812) [#2](https://highmarkhealth.wd1.myworkdayjobs.com/highmark/job/PA-Working-at-Home---Pennsylvania/Summer-2027-Software-Engineer-enGen-Undergraduate-Intern_J290027) |
| Hive Financial Systems | Software Internship-2027 | Software | Atlanta, Georgia | Python, C#, TypeScript, JavaScript | Oct 26, 2026 | [Apply](https://job-boards.greenhouse.io/hivefinancialsystems/jobs/5274887007) |
| PTC ✓ | Onshape Software Engineer Intern (Summer 2027) | Software | Boston, MA, USA | Java, C++, TypeScript, JavaScript | Oct 26, 2026 | [Apply](https://ptc.wd1.myworkdayjobs.com/ptc/job/Boston-MA-USA/Software-Engineer-Intern--Summer-2027-_JR112943) |
| Scout AI | AI Engineer Intern - Fury Team (Summer 2027) | Data & ML/AI | Sunnyvale, CA | Python, PyTorch, TensorFlow | Oct 23, 2026 | [Apply](https://jobs.ashbyhq.com/scout-ai/3b639e39-abd7-4a0c-9bea-e1cd0a72db99) |
| ID.me | Summer Intern 2027 - Analytics Engineer Intern | Data & ML/AI | Mountain View, CA | LLMs, dbt, Snowflake | Oct 23, 2026 | [Apply](https://job-boards.greenhouse.io/idmeuniversityrecruiting/jobs/8041991003) |
| KLA ✓ | Software Engineer Intern (C++, Linux) – Summer 2027 | Software | Milpitas, CA | C++, Linux, Python, JavaScript | Oct 23, 2026 | [Apply](https://kla.wd1.myworkdayjobs.com/UR/job/Milpitas-CA/Software-Engineer-Intern--C----Linux----Summer-2027_2641878) |
| Langan Engineering & Environmental Services | Intern/Co-op - Cyber Security (Spring & Summer 2027) | Security | Parsippany, NJ | No skills listed | Oct 22, 2026 | [Apply](https://job-boards.greenhouse.io/langanengineeringandenvironmentalservicesllc/jobs/4451342009) |
| WSP | Transportation Data Analyst Intern - Summer 2027 | Data & ML/AI | Seattle, WA, United States | Python, Git | Oct 22, 2026 | [Apply](https://emit.fa.ca3.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_2001/job/97952) |
| CVS Health | Innovation & Technology Internship - Software Engineering: Data & Intelligence Summer 2027 Graduate 🛂 | Data & ML/AI | NY - New York | Python, Java, JavaScript, SQL | Oct 22, 2026 | [Apply](https://cvshealth.wd1.myworkdayjobs.com/CVS_Health_Careers/job/NY---New-York/Innovation---Technology-Internship--Software-Engineering--Data---Intelligence-Summer-2027-Graduate_R1081128) |
| CVS Health | Innovation & Technology Internship - Software Engineering: Data & Intelligence Summer 2027 Undergrad 🛂 | Data & ML/AI | NY - New York | Python, Java, JavaScript, SQL | Oct 22, 2026 | [Apply](https://cvshealth.wd1.myworkdayjobs.com/CVS_Health_Careers/job/NY---New-York/Innovation---Technology-Internship--Software-Engineering--Data---Intelligence-Summer-2027-Undergrad_R1081114) |
| Sierra Nevada Corporation | Systems Security Engineer Intern - Summer 2027 (For SNC Summer 2026 Interns Only) 🇺🇸 | Security | Hagerstown, MD | No skills listed | Oct 22, 2026 | [Apply](https://snc.wd1.myworkdayjobs.com/snc_external_career_site/job/Hagerstown-MD/Systems-Security-Engineer-Intern---Summer-2027--For-SNC-Summer-2026-Interns-Only-_R0030540) |
| Nissan | Cyber Security Intern - Summer 2027 - Smyrna, TN 🛂 | Security | Smyrna +1 more | No skills listed | Oct 22, 2026 | [Apply](https://alliance.wd3.myworkdayjobs.com/nissanjobs/job/Smyrna-Tennessee---United-States-of-America/Cyber-Security-Intern---Summer-2027---Smyrna--TN_R00214879) |
| InfiniteQuant | Quantitative Researcher - Internship - Summer 2027 | Quant | New York, NY, United States | Python, C++, Pandas | Oct 22, 2026 | [Apply](https://jobs.smartrecruiters.com/InfiniteQuant/744000157170821) |
| Metalenz | Camera Software Intern Summer 2027 | Software | Boston, MA | C++ | Oct 21, 2026 | [Apply](https://jobs.ashbyhq.com/metalenz/979c12dd-e71a-41b5-9c5f-a0d7204a22f6) |
| GlobalFoundries | Software Engineering Intern, Cloud Platform (Summer 2027) | Software | USA - California - Santa Clara | No skills listed | Oct 21, 2026 | [Apply](https://globalfoundries.wd1.myworkdayjobs.com/External/job/USA---California---Santa-Clara/Software-Engineering-Intern--Cloud-Platform--Summer-2027-_JR-2604034) |
| DP World | Information Security Intern 🛂 | Security | Charlotte, NC, United States | Linux | Oct 21, 2026 | [Apply](https://ehpv.fa.em2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/27404) |
| Smith+Nephew ✓ | Intern Computer Vision Software Engineering | Data & ML/AI | Andover, MA | Computer Vision, Python, C++, MATLAB | Oct 21, 2026 | [Apply](https://smithnephew.wd5.myworkdayjobs.com/External/job/Andover-MA/Intern-Computer-Vision-Software-Engineering_R92964) |
| Smith+Nephew ✓ | Intern Agentic AI Software Engineering | Data & ML/AI | Andover, MA | Python, LLMs | Oct 21, 2026 | [Apply](https://smithnephew.wd5.myworkdayjobs.com/External/job/Andover-MA/Intern-Agentic-AI-Software-Engineering_R92953) |
| Salesforce ✓ | Summer 2027 Intern - AI Research | Data & ML/AI | California - Palo Alto | Python, PyTorch, LLMs, Computer Vision | Oct 20, 2026 | [Apply](https://salesforce.wd12.myworkdayjobs.com/Futureforce_Internships/job/California---Palo-Alto/Summer-2027-Intern---AI-Research_JR365111) |
| Quest Analytics | Data Engineer Intern - Summer 2027 🛂 | Data & ML/AI | Overland Park, KS | Python, SQL | Oct 20, 2026 | [Apply](https://jobs.lever.co/questanalytics/1ae59516-1e3c-4206-b9c5-9b6bf79b63c0) |
| Greystone | Salesforce Developer Intern - Summer 2027 | Software | New York, NY | Java, C#, JavaScript, SQL | Oct 20, 2026 | [Apply](https://greyco.wd108.myworkdayjobs.com/GTI/job/New-York-NY/Summer-2027---Salesforce-Developer-Intern_JR0000144) |
| Applied Materials ✓ | 2027 Summer Intern, Software Engineer, Bachelors Degree (Santa Clara) | Software | Santa Clara,CA | C++, C# | Oct 20, 2026 | [Apply](https://amat.wd1.myworkdayjobs.com/External/job/Santa-ClaraCA/XMLNAME-2027-Summer-Intern--Software-Engineer--Bachelors-Degree--Santa-Clara-_R2630672) |
| Integrate | Software Engineering Intern (Summer 2027) | Software | Seattle, WA | Python, Rust, TypeScript, JavaScript | Oct 20, 2026 | [Apply](https://jobs.ashbyhq.com/integrate/7681f59b-70c0-414b-96d9-ae8925cc2ed3) |
| TruStage 🆁 | Information Technology - Development and Infrastructure Internship (hybrid) | Software | Wisconsin - Remote | C#, JavaScript, React, Angular | Oct 20, 2026 | [Apply](https://trustage.wd1.myworkdayjobs.com/TruStage/job/Wisconsin---Remote/Enterprise-Information---Technology-Internship--Hybrid-_R-012155) |
| Philips | Intern – R&D Front-End Innovation Intern - Oral Healthcare – Bothell, WA – Summer 2027 | Other | Bothell, Washington, United States | No skills listed | Oct 20, 2026 | [Apply](https://philips.wd3.myworkdayjobs.com/jobs-and-careers/job/Bothell-Washington-United-States/Intern---R-D-Front-End-Innovation-Intern---Oral-Healthcare---Bothell--WA---Summer-2027_593146) |
| Nissan | AI Agent Architect Intern - Summer 2027 - Farmington Hills, MI 🛂 | Data & ML/AI | Farmington Hills +1 more | Python, SQL, LLMs, AWS | Oct 20, 2026 | [Apply](https://alliance.wd3.myworkdayjobs.com/nissanjobs/job/Farmington-Hills-Michigan---United-States-of-America/AI-Agent-Architect---Summer-2027---Farmington-Hills--MI_R00214218) |
| Scale AI ✓ | Machine Learning Research Intern (Summer 2027) | Data & ML/AI | New York, NY; San Francisco, CA | Python, JavaScript, LLMs | Oct 19, 2026 | [Apply](https://job-boards.greenhouse.io/scaleai/jobs/4735665005) |
| Nissan | AI Autonomous Driving Verification & Validation Intern - Summer 2027 - Santa Clara, CA 🛂 | Data & ML/AI | Santa Clara +1 more | Python, PyTorch, TensorFlow | Oct 19, 2026 | [Apply](https://alliance.wd3.myworkdayjobs.com/nissanjobs/job/Santa-Clara-California---United-States-of-America/AI-Autonomous-Driving-Verification---Validation-Intern---Summer-2027---Santa-Clara--CA_R00214263) |
| GlobalFoundries | AI/ML Systems Engineering Intern (Summer 2027) | Data & ML/AI | USA - Texas - Richardson | Python, PyTorch, TensorFlow, Pandas | Oct 19, 2026 | [Apply](https://globalfoundries.wd1.myworkdayjobs.com/External/job/USA---Texas---Richardson/AI-ML-Systems-Engineering-Intern--Summer-2027-_JR-2604051) |
| The Toro Company | Cloud Software Development Intern - The Toro Company 🛂 | Software | Frederick, CO | No skills listed | Oct 19, 2026 | [Apply](https://ttc.wd1.myworkdayjobs.com/Toro_External_Careers/job/Frederick-CO/Cloud-Software-Development-Intern---The-Toro-Company_JR17498) |
| Zebra Technologies ✓ | 2027 Summer Internship (US) - Software Engineer 🛂 _(5 openings)_ | Software | Holtsville, New York | Python, Java, JavaScript, LLMs | Oct 19, 2026 | [Apply](https://zebra.wd501.myworkdayjobs.com/Zebra_careers/job/Holtsville-New-York/XMLNAME-2027-Summer-Internship--US----Software-Engineer_JR103625) [#2](https://zebra.wd501.myworkdayjobs.com/Zebra_careers/job/Holtsville-New-York/XMLNAME-2027-Summer-Internship--US----Software-Engineer_JR103626) [#3](https://zebra.wd501.myworkdayjobs.com/Zebra_careers/job/Holtsville-New-York/XMLNAME-2027-Summer-Internship--US----Software-Engineer_JR103638) [#4](https://zebra.wd501.myworkdayjobs.com/Zebra_careers/job/Holtsville-New-York/XMLNAME-2027-Summer-Internship--US----Software-Engineer_JR103645) [#5](https://zebra.wd501.myworkdayjobs.com/Zebra_careers/job/Holtsville-New-York/XMLNAME-2027-Summer-Internship--US----Software-Engineer_JR103657) |
| Inversion Space | Vehicle Software Engineer - Summer Internship 2027 🇺🇸 | Software | Playa Vista, California, United States | Python, C++, Rust, Linux | Oct 19, 2026 | [Apply](https://job-boards.greenhouse.io/inversionspace/jobs/4745083005) |
| RTX | Software Engineering Intern (Summer 2027) 🇺🇸 _(2 openings)_ | Software | US-IA-CEDAR RAPIDS-121 ~ 350 Collins Rd… | Python, C++, Rust, Linux | Oct 19, 2026 | [Apply](https://globalhr.wd5.myworkdayjobs.com/rec_rtx_ext_gateway/job/US-IA-CEDAR-RAPIDS-121--350-Collins-Rd-NE--BLDG-121/Software-Engineering-Intern--Summer-2027-_01880499) [#2](https://globalhr.wd5.myworkdayjobs.com/Private_Posting_No_TMP/job/US-IA-CEDAR-RAPIDS-121--350-Collins-Rd-NE--BLDG-121/Software-Engineering-Intern--Summer-2027-_01888146) |
| Ryan | Summer 2027 Intern, Software Engineering | Software | Plano TX | Python, C#, TypeScript, React | Oct 16, 2026 | [Apply](https://ryan.wd1.myworkdayjobs.com/RyanCareers/job/Plano/Summer-2027-Intern--Software-Engineering_R0020843-1) |
| Ryan | Summer 2027 Intern, Software Development | Software | Plano TX | Python, C#, TypeScript, React | Oct 16, 2026 | [Apply](https://ryan.wd1.myworkdayjobs.com/RyanCareers/job/Plano/Summer-2027-Intern--Software-Development_R0020822-1) |
| Mastercard | Platform Engineering Intern, Summer 2027 – St. Louis, MO, US | Software | O'Fallon, Missouri | Java, AWS, GCP, Azure | Oct 16, 2026 | [Apply](https://mastercard.wd1.myworkdayjobs.com/Campus/job/OFallon-Missouri/Platform-Engineering-Intern--Summer-2027---St-Louis--MO--US_R-284880) |
| ICF ✓ | 2027 Summer Intern, Cloud Engineer (AWS/Azure) (Reston, VA) 🛂 | Software | Reston, VA | AWS, Azure, Terraform, Git | Oct 16, 2026 | [Apply](https://icf.wd5.myworkdayjobs.com/ICFExternal_Career_Site/job/Reston-VA/XMLNAME-2027-Summer-Intern--Cloud-Engineer--AWS-Azure---Reston--VA-_R2603554) |
| Leidos ✓ 🆁 | Cloud Engineering Intern 🇺🇸 | Software | 6314 Remote/Teleworker US | Azure | Oct 16, 2026 | [Apply](https://leidos.wd5.myworkdayjobs.com/External/job/6314-RemoteTeleworker-US/Cloud-Engineering-Intern_R-00194668) |
| Quest Analytics | Software Engineer Intern - C#, ASP.NET - Summer 2027 in Kansas City 🛂 | Software | Overland Park, KS | C#, Java, C++, JavaScript | Oct 15, 2026 | [Apply](https://jobs.lever.co/questanalytics/8e5758b7-6945-4c22-9f89-3d029ca9716f) |
| Inversion Space | Avionics Embedded Software Engineer - Summer Internship 2027 🇺🇸 | Software | Playa Vista, California, United States | Python, C++, Linux, Git | Oct 15, 2026 | [Apply](https://job-boards.greenhouse.io/inversionspace/jobs/4744391005) |
| General Matter | Summer 2027 Internship - Information Security Engineer | Security | Los Angeles, CA | Python, C++, Rust, TypeScript | Oct 15, 2026 | [Apply](https://job-boards.greenhouse.io/generalmatter/jobs/5448019008) |
| Howden | Underwriting Intern, Cyber | Security | New York – 1350 Avenue Of The Americas | No skills listed | Oct 14, 2026 | [Apply](https://hyperiongrp.wd3.myworkdayjobs.com/Hyperion_External/job/New-York--1350-Avenue-Of-The-Americas/Underwriting-Intern_R0019772-1) |
| ICF ✓ | 2027 Summer Intern, AI Engineer (Reston, VA) 🇺🇸 _(2 openings)_ | Data & ML/AI | Reston, VA | Python, Java, TypeScript, JavaScript | Oct 14, 2026 | [Apply](https://icf.wd5.myworkdayjobs.com/ICFExternal_Career_Site/job/Reston-VA/XMLNAME-2027-Summer-Intern--AI-Engineer--Reston--VA-_R2603518) [#2](https://icf.wd5.myworkdayjobs.com/ICFExternal_Career_Site/job/Reston-VA/XMLNAME-2027-Summer-Intern--AI-Engineer--Reston--VA-_R2603521) |
| ICF ✓ | 2027 Summer Intern, Software Engineer (Reston, VA) 🇺🇸 | Software | Reston, VA | Python, Java, C++, JavaScript | Oct 14, 2026 | [Apply](https://icf.wd5.myworkdayjobs.com/ICFExternal_Career_Site/job/Reston-VA/XMLNAME-2027-Summer-Intern--Software-Engineer--Reston--VA-_R2603522) |
| Point72 ✓ | 2027 Summer Internship – Software Engineer | Software | New York, NY | Python, Java, C++, Git | Oct 14, 2026 | [Apply](https://boards.greenhouse.io/point72/jobs/8885733002?gh_jid=8885733002) |
| LSEG | Intern - Software Engineer | Software | New York City, United States | Python, AWS, Linux | Oct 14, 2026 | [Apply](https://lseg.wd3.myworkdayjobs.com/Graduate_Careers/job/New-York-City-United-States/Intern---Software-Engineer_R0124266-1) |
| QTS | Summer 2027 Internship: Information Security Operations Analyst 🇺🇸 | Security | US GA Atlanta Suwanee 1 DC1 | Python, Java, Tableau | Oct 14, 2026 | [Apply](https://qtsdatacenters.wd5.myworkdayjobs.com/qts/job/US-GA-Atlanta-Suwanee-1-DC1/Summer-2027-Internship--Information-Security-Operations-Analyst_R2026-2273) |
| Netflix ✓ | Software Engineer Intern - Summer 2027 | Software | Los Gatos +2 more | No skills listed | Oct 13, 2026 | [Apply](https://explore.jobs.netflix.net/careers/job/790318904468) |
| Field AI | Robotics Research, Embodied AI Intern (Spring & Summer 2027) | Data & ML/AI | Irvine, CA | Python, C++, ROS | Oct 13, 2026 | [Apply](https://jobs.lever.co/field-ai/ef35c537-b864-479f-9dbe-b30429ac7704) |
| Watts Water | End User & Infrastructure Support Intern, Summer 2027 | Software | Andover, MA Federal Street | No skills listed | Oct 13, 2026 | [Apply](https://wattswater.wd5.myworkdayjobs.com/Intern-External/job/Andover-MA-Federal-Street/IT-Network-Intern--Summer-2027_10017567) |
| Draper | Classified Cybersecurity/IT Internship (Summer 2027) 🇺🇸 | Security | Cambridge, MA | No skills listed | Oct 13, 2026 | [Apply](https://draper.wd5.myworkdayjobs.com/Draper_Careers/job/Cambridge-MA/Classified-Cybersecurity-IT-Internship--Summer-2027-_JR003021) |
| Hasbro | 2027 Summer IT & Software Internships 🛂 | Software | Renton, Washington, United States | Git | Oct 12, 2026 | [Apply](https://job-boards.greenhouse.io/hasbro/jobs/4439483009) |
| AtkinsRéalis | Software Developer Intern - Summer 2027 | Software | US.CO.Denver | C#, TypeScript, JavaScript, SQL | Oct 12, 2026 | [Apply](https://slihrms.wd3.myworkdayjobs.com/careers/job/USCODenver/Software-Developer-Intern---Summer-2027_R-161580-1) |
| Workday ✓ | Cybersecurity Engineer Intern 🛂 | Security | USA, CA, Pleasanton | Python, Java, TypeScript, JavaScript | Oct 09, 2026 | [Apply](https://workday.wd5.myworkdayjobs.com/Workday_Early_Career/job/USA-CA-Pleasanton/Cybersecurity-Engineer-Intern_JR-0110809) |
| Workday ✓ | Machine Learning Engineer Intern 🛂 | Data & ML/AI | USA, CA, Pleasanton | Python, Pandas, LLMs, AWS | Oct 09, 2026 | [Apply](https://workday.wd5.myworkdayjobs.com/Workday_Early_Career/job/USA-CA-Pleasanton/Machine-Learning-Engineer-Intern_JR-0110812) |
| Workday ✓ | Software Application Development Engineer Intern 🛂 | Software | USA, CA, Pleasanton | Python, Java, C++, JavaScript | Oct 09, 2026 | [Apply](https://workday.wd5.myworkdayjobs.com/Workday_Early_Career/job/USA-CA-Pleasanton/Software-Application-Development-Engineer-Intern_JR-0110811) |
| DoorDash ✓ | Software Engineer, Intern - Labs (Summer 2027) | Software | San Francisco, CA; Sunnyvale, CA | Python, Java, SQL, Kotlin | Oct 08, 2026 | [Apply](https://job-boards.greenhouse.io/doordashusa/jobs/8263774) |
| IMC Trading ✓ | Machine Learning Engineer Intern - Summer 2027 | Data & ML/AI | New York, United States | Python, C++ | Oct 08, 2026 | [Apply](https://job-boards.eu.greenhouse.io/imc/jobs/4962456101) |
| Jones Lang LaSalle (JLL) | AI Intern Summer 2027 Internship - Los Angeles, CA 🛂 | Data & ML/AI | Los Angeles, CA | Python, SQL, Pandas, LLMs | Oct 08, 2026 | [Apply](https://jll.wd1.myworkdayjobs.com/jllcareers/job/Los-Angeles-CA/AI-Intern-Summer-2027-Internship---Los-Angeles--CA_REQ539393) |
| Modernizing Medicine | Software Engineering Intern | Software | Boca Raton, FL | Python, Java, C#, Go | Oct 08, 2026 | [Apply](https://modmed.wd501.myworkdayjobs.com/ModMed12/job/Boca-Raton-FL/Software-Engineering-Intern_R5148) |
| Moog | Intern, Computer Science | Software | Torrance, CA | No skills listed | Oct 08, 2026 | [Apply](https://moog.wd5.myworkdayjobs.com/moog_external_career_site/job/Torrance-CA/Intern--Computer-Science_R-26-19819) |
| Rugged Robotics | Robotic Software Intern/Co-op (Spring or Summer 2027) | Software | Houston, TX | Python, C++ | Oct 08, 2026 | [Apply](https://job-boards.greenhouse.io/ruggedrobotics/jobs/4730908005) |
| Apple Bank | 2027 Summer Intern- Information Security 🛂 | Security | New York, NY | No skills listed | Oct 07, 2026 | [Apply](https://applebank.wd5.myworkdayjobs.com/applebankcareers/job/New-York-NY/XMLNAME-2027-Summer-Intern--Information-Security_2026-1416) |
| RTX | Software Engineering Co-op (Spring/Summer 2027) _(3 openings)_ | Software | US-IA-CEDAR RAPIDS-130 ~ 5350 C Ave NE… | C++, Linux | Oct 07, 2026 | [Apply](https://globalhr.wd5.myworkdayjobs.com/rec_rtx_ext_gateway/job/US-IA-CEDAR-RAPIDS-130--5350-C-Ave-NE--BLDG-130/Software-Engineering-Co-op--Spring-Summer-2027-_01879726) [#2](https://globalhr.wd5.myworkdayjobs.com/rec_rtx_ext_gateway/job/US-IA-CEDAR-RAPIDS-130--5350-C-Ave-NE--BLDG-130/Software-Engineering-Co-op--Spring-Summer-2027-_01881996) [#3](https://globalhr.wd5.myworkdayjobs.com/rec_rtx_ext_gateway/job/US-IA-CEDAR-RAPIDS-130--5350-C-Ave-NE--BLDG-130/Software-Engineering-Co-op--Spring-Summer-2027-_01882134) |
| Leidos ✓ | Software Engineer Intern 🇺🇸 | Software | Arlington, VA | Python, Java, C++, Rust | Oct 06, 2026 | [Apply](https://leidos.wd5.myworkdayjobs.com/External/job/Arlington-VA/Software-Engineer-Intern_R-00193933) |
| Courier Health | Software Engineering Intern (Summer 2027) | Software | New York, New York, United States | TypeScript, React, GraphQL, AWS | Oct 06, 2026 | [Apply](https://job-boards.greenhouse.io/courierhealth/jobs/5258913007) |
| Pure Storage ✓ | Software Engineer Intern (Summer 2027) | Software | Santa Clara, California | C++ | Oct 06, 2026 | [Apply](https://job-boards.greenhouse.io/purestorage/jobs/8249749) |
| ABB ✓ | AI Engineering, Business Systems Intern- Summer 2027 🛂 | Data & ML/AI | USA, NC, Cary | Python, SQL, LLMs, Git | Oct 06, 2026 | [Apply](https://abb.wd3.myworkdayjobs.com/external_career_page/job/USA-NC-Cary/AI-Engineering--Business-Systems-Intern--Summer-2027_JR00048714) |
| ABB ✓ | AI Engineering, ERP Intern- Summer 2027 🛂 | Data & ML/AI | USA, NC, Cary | Python, SQL, LLMs, Git | Oct 06, 2026 | [Apply](https://abb.wd3.myworkdayjobs.com/external_career_page/job/USA-NC-Cary/AI-Engineering--ERP-Intern--Summer-2027_JR00048711) |
| Jabil ✓ | AI Transformation Intern | Data & ML/AI | Austin, TX | LLMs | Oct 06, 2026 | [Apply](https://jabil.wd5.myworkdayjobs.com/Jabil_Careers/job/Austin-TX/AI-Transformation-Intern_J2466044) |
| Jain Global | Data Engineer Intern | Data & ML/AI | New York, New York | Python, SQL, React | Oct 05, 2026 | [Apply](https://jainglobal.wd5.myworkdayjobs.com/ExternalSite/job/New-York-New-York/Data-Engineer-Intern_JR100605-1) |
| Jain Global | Quant Research Intern, Systematic Trading | Quant | New York, New York | Python | Oct 05, 2026 | [Apply](https://jainglobal.wd5.myworkdayjobs.com/ExternalSite/job/New-York-New-York/Quant-Research-Intern--Systematic-Trading_JR100603-1) |
| Midland States Bank | Intern - IT Infrastructure | Software | Effingham, IL | Python | Oct 05, 2026 | [Apply](https://midlandsb.wd1.myworkdayjobs.com/msbcareers/job/Effingham-IL/Intern---IT-Infrastructure_JR1471) |
| Affirm ✓ | Software Engineer Intern (Summer 2027), Early Career | Software | San Francisco, California, United States | Python, Java, C++, JavaScript | Oct 02, 2026 | [Apply](https://job-boards.greenhouse.io/affirm/jobs/8011590003) |
| HNTB ✓ | Intern - AI Business Process Developer (Summer 2027) 🛂 | Data & ML/AI | Austin, TX | Python, C#, SQL | Oct 02, 2026 | [Apply](https://hntb.wd5.myworkdayjobs.com/hntb_careers/job/Austin-TX/Intern---AI-Business-Process-Developer--Summer-2027-_R-31865-1) |
| Bedrock Robotics | 2027 Internship Behavior ML Engineer, Learned Manipulation Policies | Data & ML/AI | San Francisco, CA | Python, PyTorch | Oct 02, 2026 | [Apply](https://jobs.ashbyhq.com/bedrock-robotics/96a6423e-7439-4cb4-9109-117b14e47f7c) |
| xAI | Summer 2027 Software Engineering Internship/Co-op | Software | Palo Alto, CA | Python, Java, C++, C# | Oct 02, 2026 | [Apply](https://job-boards.greenhouse.io/xai/jobs/5255111007) |
| Nelnet | Intern - IT Software Engineer .NET (Summer 2027) | Software | Lincoln, NE | Angular | Oct 02, 2026 | [Apply](https://nelnet.wd1.myworkdayjobs.com/MyNelnet/job/Lincoln-NE/Intern---IT-Software-Engineer-NET--Summer-2027-_R23198) |
| Vanguard | College to Corporate IT Internship-Risk & Security Engineer (PA) | Security | Malvern, PA | No skills listed | Oct 02, 2026 | [Apply](https://vanguard.wd5.myworkdayjobs.com/vanguard_external/job/Malvern-PA/College-to-Corporate-IT-Internship-Risk---Security-Engineer--PA-_182784) |
| Pinterest ✓ | Master's Machine Learning Internship 2027 (USA) | Data & ML/AI | San Francisco +11 more | Python, Java, C++, PyTorch | Oct 01, 2026 | [Apply](https://www.pinterestcareers.com/jobs/?gh_jid=8138090) |
| Datacor 🆁 | Summer 2027 AI Engineer Intern | Data & ML/AI | Remote, US | Python, Java, C++, LLMs | Oct 01, 2026 | [Apply](https://job-boards.greenhouse.io/datacor/jobs/5242412007) |
| The Federal Reserve System | Summer 2027 Intern-Cloud Engineering 🛂 | Software | Chicago, IL | No skills listed | Oct 01, 2026 | [Apply](https://rb.wd5.myworkdayjobs.com/FRS/job/Chicago-IL/Summer-2027-Intern-Cloud-Engineering_R-0000033614) |
| The Federal Reserve System | Summer 2027 Intern-Computer Science and Software Engineering 🛂 | Software | Chicago, IL | No skills listed | Oct 01, 2026 | [Apply](https://rb.wd5.myworkdayjobs.com/FRS/job/Chicago-IL/Summer-2027-Intern-Computer-Science-and-Software-Engineering_R-0000033637) |
| Varda Space | Cybersecurity Internship - Summer 2027 🇺🇸 | Security | El Segundo, California, United States | Python, Bash | Oct 01, 2026 | [Apply](https://job-boards.greenhouse.io/vardaspace/jobs/8005821003?gh_jid=8005821003) |
| Varda Space | Flight Software Internship - Summer 2027 🇺🇸 | Software | El Segundo, California, United States | C++, Linux | Oct 01, 2026 | [Apply](https://job-boards.greenhouse.io/vardaspace/jobs/8010159003?gh_jid=8010159003) |
| Beta Technologies | Software, Controls & Autonomy Internships - Summer 2027 🆕 | Software | South Burlington, Vermont, United States | Python, C++, MATLAB, Git | Sep 30, 2026 | [Apply](https://job-boards.greenhouse.io/summer2027/jobs/4399941009) |
| DoorDash ✓ | Machine Learning Intern (Masters) - Summer 2027 | Data & ML/AI | San Francisco +7 more | Python, Java, C++, Go | Sep 23, 2026 | [Apply](https://job-boards.greenhouse.io/doordashusa/jobs/8204111) |
| Robinhood | Software Engineering Intern, iOS (Summer 2027) | Software | Menlo Park, CA | Swift | Sep 14, 2026 | [Apply](https://boards.greenhouse.io/robinhood/jobs/8417735?t=gh_src=&gh_jid=8417735) |
| Robinhood | Software Engineering Intern, Android (Summer 2027) | Software | Menlo Park, CA; New York, NY | Kotlin | Sep 14, 2026 | [Apply](https://boards.greenhouse.io/robinhood/jobs/8142961?t=gh_src=&gh_jid=8142961) |
| Figma ✓ | Software Engineer Intern (Summer 2027) | Software | San Francisco, CA • New York, NY | Python, Java, C++, JavaScript | Sep 14, 2026 | [Apply](https://boards.greenhouse.io/figma/jobs/6143238004?gh_jid=6143238004) |
| DoorDash ✓ | Software Engineer, Intern (Summer 2027) - US | Software | New York +9 more | Python, Java, SQL, Kotlin | Sep 14, 2026 | [Apply](https://job-boards.greenhouse.io/doordashusa/jobs/8171041) |
| Coinbase ✓ | Machine Learning Engineer Intern | Data & ML/AI | Hybrid - San Francisco, CA | Python, PyTorch, TensorFlow, LLMs | Sep 08, 2026 | [Apply](https://www.coinbase.com/careers/positions/8175441?gh_jid=8175441) |
| Coinbase ✓ | Analytics Engineer Intern | Data & ML/AI | Hybrid - New York, NY | Python, SQL, LLMs | Sep 08, 2026 | [Apply](https://www.coinbase.com/careers/positions/8175471?gh_jid=8175471) |
| Notion | Software Engineer Intern (Summer 2027) | Software | San Francisco, California | Python, TypeScript, LLMs, React | Aug 14, 2026 | [Apply](https://jobs.ashbyhq.com/notion/3fba1c39-c5cb-47d7-9ad2-1cec4d7e9d0c) |
| Hudson River Trading ✓ | Software Engineering Internship (C++ or Python) – Summer 2027 | Software | Austin +11 more | Python, C++ | Jul 13, 2026 | [Apply](https://www.hudsonrivertrading.com/careers/job/?gh_jid=8052083) |
| Anduril | 2027 Software Engineer Intern | Software | Atlanta +26 more | Python, Java, C++, Rust | Jun 10, 2026 | [Apply](https://boards.greenhouse.io/andurilindustries/jobs/5148079007?gh_jid=5148079007) |
| Databricks ✓ | Software Engineering Intern (2027) | Software | Bellevue +7 more | Python, Java, C++, Databricks | Aug 04, 2023 | [Apply](https://databricks.com/company/careers/open-positions/job?gh_jid=6865687002) |

## Recently posted — cycle not stated  (163 roles)

These postings never name a cycle — not in the title, not in the posting text — so neither do we. They're recent tech internships (posted within the last few weeks), often exactly the early drops worth applying to first; we just can't tell you which cycle they're for, and we'd rather say so than guess. The moment a posting's own text states a cycle, the role moves up into that section automatically.

| Company | Role | Category | Location | Skills | Posted | Apply |
|---|---|---|---|---|---|---|
| Evolve Technology | Front-End Software Engineering Intern (Summer 27') 🆕 | Software | Waltham, Massachusetts, United States | TypeScript, React, Git | Dec 18, 2026 | [Apply](https://apply.workable.com/evolv-technology/j/164E81E772/) |
| Ambiq | MCU Software Security Summer Intern 🛂 🆕 | Security | Austin, Texas, United States | Python | Dec 18, 2026 | [Apply](https://job-boards.greenhouse.io/ambiqmicroinc/jobs/4469944009) |
| Tokio Marine North America Services | Software Engineering Intern – Application Development - Hybrid, Bala Cynwyd, PA 🆕 | Software | Bala Cynwyd, PA | No skills listed | Dec 18, 2026 | [Apply](https://tmnas.wd5.myworkdayjobs.com/externalcareerstmnas/job/Bala-Cynwyd-PA/SW_10001236) |
| Copart ✓ | Software Engineer Intern 🆕 | Software | Dallas, TX - Headquarters | Java, JavaScript, SQL, Angular | Dec 18, 2026 | [Apply](https://copart.wd12.myworkdayjobs.com/copart/job/Dallas-TX---Headquarters/Software-Engineer-Intern_JR113397) |
| Prophet | Software Engineer Intern — AI Foundry & Digital Growth 🆕 | Data & ML/AI | New York | Python, TypeScript, SQL, LLMs | Dec 17, 2026 | [Apply](https://job-boards.greenhouse.io/prophet/jobs/4765482005) |
| Honeywell | Cybersecurity Data Engineering & AI/Analytics Intern 🇺🇸 🆕 | Data & ML/AI | Charlotte, NC, United States | Python, SQL, LLMs, Azure | Dec 17, 2026 | [Apply](https://ibqbjb.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/156200) |
| SPS Commerce | Software Engineer Intern 🆕 | Software | US MN Minneapolis Office | Python, Java, JavaScript, React | Dec 17, 2026 | [Apply](https://spscommerce.wd108.myworkdayjobs.com/SPS/job/US-MN-Minneapolis-Office/Software-Engineer-Intern_R-001621) |
| The New York Times ✓ | Cybersecurity Intern 🆕 | Security | New York, NY | LLMs | Dec 17, 2026 | [Apply](https://job-boards.greenhouse.io/thenewyorktimes/jobs/4765079005) |
| Nokia | Bell Labs Applied AI/ML Research Solutions Intern 🆕 | Data & ML/AI | United States | Python, PyTorch | Dec 17, 2026 | [Apply](https://fa-evmr-saasfaprod1.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/42941) |
| Honeywell | Full Stack Software Engineer Co-op - Masters (Atlanta, GA) 🆕 | Software | Atlanta, GA, United States | Python, Java, C++ | Dec 17, 2026 | [Apply](https://ibqbjb.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/159306) |
| Intuitive Surgical ✓ | Software Engineering Intern 🆕 | Software | Sunnyvale, CA, United States | Python, C++, Kubernetes, Docker | Dec 17, 2026 | [Apply](https://jobs.smartrecruiters.com/Intuitive/744000167742699) |
| Monolithic Power Systems ✓ | iOS / iPadOS Engineering Intern 🆕 | Software | San Jose - California | Swift, LLMs, Git | Dec 17, 2026 | [Apply](https://monolithicpower.wd12.myworkdayjobs.com/MPS_Careers/job/San-Jose---California/iOS---iPadOS-Engineering-Intern_R-2190) |
| TerraPower | AI Developer Intern 🆕 | Data & ML/AI | Bellevue, WA | Python, LLMs, React, Azure | Dec 16, 2026 | [Apply](https://job-boards.greenhouse.io/terrapowerllc/jobs/4557005009) |
| Copart ✓ | AI Engineer Intern 🆕 | Data & ML/AI | Dallas, TX - Headquarters | Python, Java, SQL, PyTorch | Dec 16, 2026 | [Apply](https://copart.wd12.myworkdayjobs.com/copart/job/Dallas-TX---Headquarters/AI-Engineer-Intern_JR113247) |
| Nokia | Bell Labs Machine Learning & AI Intern | Data & ML/AI | United States | No skills listed | Dec 16, 2026 | [Apply](https://fa-evmr-saasfaprod1.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/42732) |
| Corcept Therapeutics | Oncology Data Strategy, Digital & Infrastructure Intern | Data & ML/AI | Redwood City, California, United States | SQL | Dec 15, 2026 | [Apply](https://www.corcept.com/careers/current-opportunities/?gh_jid=6290315004) |
| Empire State Realty Trust | AI Intern | Data & ML/AI | New York, New York, United States | Python, Java, JavaScript, LLMs | Dec 15, 2026 | [Apply](https://jobs.lever.co/esrtreit/86ac6ccc-33d8-4130-8cf2-969a9a78c18d) |
| Woven | Machine Learning Platform Engineer (Internship) | Data & ML/AI | Palo Alto, CA | Python, Go, AWS, GCP | Dec 15, 2026 | [Apply](https://jobs.lever.co/woven-by-toyota/bdfc9bba-b623-4c73-a45e-88341a15bc4c) |
| Savannah River National Laboratory | ASPIRE Software Developer Undergraduate Intern 🇺🇸 | Software | Aiken, SC, United States | Python, C#, SQL, Linux | Dec 15, 2026 | [Apply](https://ewvl.fa.us8.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/2164) |
| Keyfactor 🆁 | Software Development Intern, Analytics & AI 🆕 | Data & ML/AI | United States (Remote) | Python, C# | Dec 14, 2026 | [Apply](https://job-boards.greenhouse.io/keyfactorinccampusrecruiting/jobs/6290647004) |
| Farm Credit Bank of Texas ✓ | Data Engineer Intern - Cloud Data Platform, ML & AI | Data & ML/AI | Austin, TX | Python, SQL, LLMs, AWS | Dec 14, 2026 | [Apply](https://job-boards.greenhouse.io/farmcreditbankoftexas/jobs/4551802009) |
| Guardify | Software Engineering Intern | Software | Omaha, Nebraska, United States | No skills listed | Dec 14, 2026 | [Apply](https://guardify.recruitee.com/o/software-engineering-intern-1) |
| City of Greeley | Intern (II-III) - AI Development and Testing | Data & ML/AI | Greeley, CO, United States | Python, JavaScript | Dec 14, 2026 | [Apply](https://elvp.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1001/job/2857) |
| Oracle | Intern Conversion - Platform Software Engineer | Software | United States | No skills listed | Dec 12, 2026 | [Apply](https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_45001/job/353768) |
| Oracle | Intern Conversion - Application Software Engineer | Software | United States | No skills listed | Dec 12, 2026 | [Apply](https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_45001/job/353769) |
| Blue Sky Innovators | DevSecOps and Cybersecurity Intern CCI, Secret Clearance Eligible 🇺🇸 | Security | Reston, VA | LLMs | Dec 11, 2026 | [Apply](https://job-boards.greenhouse.io/blueskyinnovators/jobs/5509134008) |
| Rescale ✓ 🆁 | Intern - Software Engineer, Agent Platform | Software | Remote (United States) | Python, Java | Dec 11, 2026 | [Apply](https://jobs.ashbyhq.com/rescale/e8cc3cce-efc0-4d25-82a1-da198842248f) |
| Toyota Research Institute ✓ | Human-Centered AI Research Intern, Human Computer Interaction | Data & ML/AI | Los Altos, CA | Git | Dec 11, 2026 | [Apply](https://jobs.lever.co/tri/84e8a9b2-9835-4e89-ab1a-f7915341237e) |
| Celonis ✓ | Summernaut Program - AI & Management Consulting (Value Engineering) Summer Intern 🛂 | Data & ML/AI | New York, US, New York | Python, SQL, Tableau | Dec 10, 2026 | [Apply](https://job-boards.greenhouse.io/celonis/jobs/8225282003?gh_jid=8225282003) |
| Legend Biotech | Process Data Analyst Intern | Data & ML/AI | Somerset, New Jersey, United States | No skills listed | Dec 10, 2026 | [Apply](https://job-boards.greenhouse.io/legendcareers/jobs/4762662005) |
| Menasha Corporation | Data Analyst Intern | Data & ML/AI | Neenah, Wisconsin | LLMs | Dec 10, 2026 | [Apply](https://menasha.wd12.myworkdayjobs.com/menashacorp/job/Neenah-Wisconsin/Data-Analyst-Intern_R16500) |
| Emerson Electric | Cloud Software Engineering Intern 🛂 | Software | Austin, TX, United States | Python, Azure, Kubernetes, Git | Dec 09, 2026 | [Apply](https://hdjq.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/26008995) |
| Base Power | Embedded Software Engineering Intern | Software | Austin, TX | C++, Linux | Dec 09, 2026 | [Apply](https://jobs.ashbyhq.com/base-power/a8ee9a66-e90b-42c2-a4a2-28d997c3e8c7) |
| Marmon Holdings | AI Development Intern, Data Services Intern | Data & ML/AI | Chicago, IL | Python, TypeScript, JavaScript, SQL | Dec 08, 2026 | [Apply](https://marmon.wd501.myworkdayjobs.com/Marmon_Internships/job/Chicago-IL/AI-Development-Intern--Data-Services-Intern_JR0000047460) |
| Geoprobe Systems | Software Development Intern | Software | Salina, Kansas, United States | C#, JavaScript, SQL, Vue | Dec 08, 2026 | [Apply](https://apply.workable.com/geoprobe/j/C17B5D6E69/) |
| Amazon ✓ | Applied Scientist Intern, Prime Air Flight Sciences — Vehicle Design, Modeling, & Test,  Vehicle Design & Test, Prime Air-Dev | Data & ML/AI | Seattle, Washington, USA | Python, C++, MATLAB | Dec 08, 2026 | [Apply](https://www.amazon.jobs/en/jobs/10623992/applied-scientist-intern-prime-air-flight-sciences-vehicle-design-modeling-test-vehicle-design-test-prime-air-dev) |
| Honeywell | Cyber Security Intern – Identity & Access Management (IAM) 🇺🇸 | Security | Phoenix, AZ, United States | Azure | Dec 08, 2026 | [Apply](https://ibqbjb.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/158455) |
| JBT Marel | Software/Controls Engineering Intern | Software | US - Sandusky, OH | Python, C++, C#, Git | Dec 08, 2026 | [Apply](https://jbtm.wd108.myworkdayjobs.com/jbt_marel_career_site/job/US---Sandusky-OH/Software-Controls-Engineering-Intern_25673-1) |
| HRL Laboratories | GNC Embedded Software Engineer - Co-Op | Software | Malibu, CA | Python, C++, Rust, Git | Dec 08, 2026 | [Apply](https://jobs.lever.co/dodmg/c83a4640-9804-4c03-9964-f148665318c4) |
| Samsung | Intern, Generative AI Software Engineer | Data & ML/AI | San Diego +2 more | LLMs, Python | Dec 08, 2026 | [Apply](https://job-boards.greenhouse.io/samsungsemiconductor/jobs/8227801003) |
| Woven | Machine Learning Engineer, Vehicle Pose Sensor Fusion (Internship) | Data & ML/AI | Palo Alto, CA | Python, PyTorch, Computer Vision | Dec 08, 2026 | [Apply](https://jobs.lever.co/woven-by-toyota/11749443-9b77-4ab9-8f88-3a60a73fcbcd) |
| Echodyne | Summer Intern - Software Test Engineering 🇺🇸 | Software | Kirkland, WA | Python, Java, JavaScript, Git | Dec 07, 2026 | [Apply](https://job-boards.greenhouse.io/echodyneinternships/jobs/4734264006) |
| Austin Sensing Company | Software Test Engineer Intern | Software | Austin, TX | Python, JavaScript, Linux, Git | Dec 07, 2026 | [Apply](https://jobs.ashbyhq.com/austinsensing/d22b37f7-0d13-406b-a7aa-527f824d036d) |
| Trace3 | Software Engineer Intern 🇺🇸 | Software | Colorado Springs, CO | No skills listed | Dec 07, 2026 | [Apply](https://job-boards.greenhouse.io/trace3/jobs/8460690?gh_jid=8460690) |
| XPENG Motors | Research Scientist Intern — Foundation Models, World Models, and Closed-Loop RL | Data & ML/AI | Santa Clara, CA | PyTorch, LLMs | Dec 07, 2026 | [Apply](https://job-boards.greenhouse.io/xpengmotors/jobs/8975276002) |
| Bosch ✓ | AI for Embedded System Intern | Data & ML/AI | Pittsburgh, PA, United States | Python, C++, LLMs | Dec 07, 2026 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000165828909) |
| Intuitive Surgical ✓ 🆁 | Computer Vision Engineering Intern | Data & ML/AI | Sunnyvale, CA, United States (Remote) | Computer Vision, Python, C++, PyTorch | Dec 07, 2026 | [Apply](https://jobs.smartrecruiters.com/Intuitive/744000165830379) |
| Seven Research | Machine Learning Engineer - Summer Intern | Data & ML/AI | New York | No skills listed | Dec 05, 2026 | [Apply](https://job-boards.greenhouse.io/sevenresearch/jobs/5503416008) |
| Rescale ✓ 🆁 | Intern - Software Engineer, AI | Data & ML/AI | Remote (United States) | Python, Java | Dec 04, 2026 | [Apply](https://jobs.ashbyhq.com/rescale/bd05ed91-5452-4e83-8698-f1445aa50912) |
| Rescale ✓ 🆁 | Intern - Agentic AI Solutions | Data & ML/AI | Remote (United States) | No skills listed | Dec 04, 2026 | [Apply](https://jobs.ashbyhq.com/rescale/c89075b5-eee3-4fbd-b104-ac25ae26e4d3) |
| TerraPower | AI Analyst Intern | Data & ML/AI | Bellevue, WA | Python, React | Dec 04, 2026 | [Apply](https://job-boards.greenhouse.io/terrapowerllc/jobs/4535287009) |
| TerraPower | Digital Twin Developer Intern | Software | Bellevue, WA | Python, React | Dec 04, 2026 | [Apply](https://job-boards.greenhouse.io/terrapowerllc/jobs/4535321009) |
| USAFacts | Graduate Research & Data Analyst Intern | Data & ML/AI | Bellevue, WA | Python, SQL | Dec 04, 2026 | [Apply](https://job-boards.greenhouse.io/usafacts/jobs/4532708009) |
| Amazon ✓ | Software Engineering Intern _(15 openings)_ | Software | San Francisco, California, USA | No skills listed | Dec 04, 2026 | [Apply](https://www.amazon.jobs/en/jobs/10619681/software-engineering-intern) [#2](https://www.amazon.jobs/en/jobs/10621262/software-engineering-intern) [#3](https://www.amazon.jobs/en/jobs/10621263/software-engineering-intern) [#4](https://www.amazon.jobs/en/jobs/10621264/software-engineering-intern) [#5](https://www.amazon.jobs/en/jobs/10621265/software-engineering-intern) [#6](https://www.amazon.jobs/en/jobs/10621266/software-engineering-intern) [#7](https://www.amazon.jobs/en/jobs/10621267/software-engineering-intern) |
| Solidigm ✓ | AI Software Engineer Intern | Data & ML/AI | Longmont, CO, United States | Python, C++, Rust, PyTorch | Dec 03, 2026 | [Apply](https://jobs.smartrecruiters.com/Solidigm/744000165085689) |
| Empire State Realty Trust | Network & Infrastructure Intern | Software | New York, New York, United States | No skills listed | Dec 02, 2026 | [Apply](https://jobs.lever.co/esrtreit/fd0e14b8-26a3-4bd7-926c-a62f6c6c1340) |
| Mayo Clinic ✓ | Intern- Computational Pathology and AI 🛂 | Data & ML/AI | Rochester, MN, United States | Java, C++, SQL, Angular | Dec 02, 2026 | [Apply](https://fa-euwp-saasfaprod1.fa.ocs.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/396828) |
| Bosch ✓ | AI Research Intern | Data & ML/AI | Pittsburgh, PA, United States | Python, PyTorch, Computer Vision | Dec 02, 2026 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000164843655) |
| Firstpremier | PREMIER Software Development Internship | Software | Sioux Falls, SD | No skills listed | Dec 02, 2026 | [Apply](https://firstpremier.wd503.myworkdayjobs.com/equest/job/Sioux-Falls-SD/PREMIER-Software-Development-Internship_R-557) |
| Minitab | DevOps Software Engineering Intern | Software | State College +2 more | Python, Bash, Azure, Kubernetes | Dec 02, 2026 | [Apply](https://job-boards.greenhouse.io/minitab/jobs/8222281003) |
| Cryptic Vector | Cyber Engineering Intern 🇺🇸 | Security | Boston +7 more | Python, C++ | Dec 01, 2026 | [Apply](https://job-boards.greenhouse.io/crypticvector/jobs/4529162009) |
| Samsung | Intern, AI Storage Systems Engineering | Data & ML/AI | San Jose, California, United States | Python, C++, Bash, LLMs | Dec 01, 2026 | [Apply](https://job-boards.greenhouse.io/samsungsemiconductor/jobs/8221383003) |
| Texas Instruments ✓ | Machine Learning Research Engineering Intern - Kilby Labs | Data & ML/AI | Dallas, TX, United States | Python, C++, PyTorch, LLMs | Dec 01, 2026 | [Apply](https://edbz.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/25020328) |
| Blacksmith | Software Engineering Intern | Software | New York City | Python, C++, Rust, TypeScript | Nov 30, 2026 | [Apply](https://jobs.ashbyhq.com/Blacksmith/0536033c-4e6a-4aa5-8418-d412a4ae6374) |
| Coco Robotics | ML Engineer Internship | Data & ML/AI | LA | C++, PyTorch, Computer Vision | Nov 30, 2026 | [Apply](https://jobs.ashbyhq.com/cocodelivery/16c75d81-08af-4d95-8dfe-15fc0516b57a) |
| Snorkel AI | Research Internship — Human AI Systems | Data & ML/AI | San Francisco, CA (Hybrid) | LLMs | Nov 30, 2026 | [Apply](https://job-boards.greenhouse.io/snorkelai/jobs/6275141004?gh_jid=6275141004) |
| Texas Instruments ✓ | Systems Engineering Intern - Edge AI | Data & ML/AI | Dallas, TX, United States | Python, MATLAB | Nov 30, 2026 | [Apply](https://edbz.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/25016332) |
| Solidigm ✓ | AI Software Engineer Intern | Data & ML/AI | San Jose, CA, United States | Python, C++, Rust, PyTorch | Nov 30, 2026 | [Apply](https://jobs.smartrecruiters.com/Solidigm/744000164417609) |
| ConnectPrep 🆁 | Data Analyst Internship 🇺🇸 | Data & ML/AI | Washington +2 more | Python, SQL, Pandas, Tableau | Nov 25, 2026 | [Apply](https://apply.workable.com/connectprep/j/9F465A2E1A/) |
| PatientPoint | Data Engineer Intern | Data & ML/AI | Cincinnati, Ohio, United States | SQL, AWS, Docker, Git | Nov 24, 2026 | [Apply](https://job-boards.greenhouse.io/patientpointinviteonly/jobs/4755910005) |
| BEUMER Group | AI Development Intern | Data & ML/AI | Somerset, New Jersey, United States | Python, SQL, LLMs, Azure | Nov 24, 2026 | [Apply](https://jobs.smartrecruiters.com/BEUMERGroup1/744000163483739) |
| Rockwell Automation ✓ | Intern, Software Engineer | Software | Milwaukee, Wisconsin, United States | No skills listed | Nov 23, 2026 | [Apply](https://rockwellautomation.wd1.myworkdayjobs.com/External-Rockwell-Automation-Early-Careers/job/Milwaukee-Wisconsin-United-States/Intern--Software-Engineer_R26-5303-1) |
| Capital Technology Group | Summer Internship - Software Development | Software | Hybrid (Silver Spring, MD) | Python, Java, JavaScript, LLMs | Nov 23, 2026 | [Apply](https://boards.greenhouse.io/capitaltg/jobs/5281563007?gh_jid=5281563007) |
| Oscar Health | Software Engineering Intern | Software | New York, New York, United States | Python, Java, C++, JavaScript | Nov 23, 2026 | [Apply](https://oscarhealth.com/careers/jobs?gh_jid=8407472) |
| Daikin Applied | Infrastructure Specialist Intern | Software | Plymouth, MN 55441 | No skills listed | Nov 21, 2026 | [Apply](https://daikinapplied.wd1.myworkdayjobs.com/Pre-Selected_Candidate_Site/job/Plymouth-MN-55441/Infrastructure-Specialist-Intern_R004445) |
| Firstpremier | PREMIER Information Security Intern | Security | Sioux Falls, SD | No skills listed | Nov 20, 2026 | [Apply](https://firstpremier.wd503.myworkdayjobs.com/equest/job/Sioux-Falls-SD/PREMIER-Information-Security-Intern_R-549) |
| Caesars Entertainment | SOC Cybersecurity Intern (Las Vegas) | Security | Las Vegas, NV, United States | No skills listed | Nov 20, 2026 | [Apply](https://edmn.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/92118) |
| University of Wyoming ✓ | Research Scientist, Associate - Wyoming Coop Unit | Data & ML/AI | MT, United States | SQL | Nov 20, 2026 | [Apply](https://eeik.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/263091) |
| Gorbel | Front-End Web Developer Co-Op | Software | USA, New York, Victor | JavaScript, HTML/CSS, .NET | Nov 20, 2026 | [Apply](https://gorbel.wd501.myworkdayjobs.com/gorbelcareers/job/USA-New-York-Victor/Front-End-Web-Developer-Co-Op_REQ-2026-2375-1) |
| Texas Instruments ✓ | Systems Engineering Intern (Robotics and AI) at Kilby Labs | Data & ML/AI | Dallas, TX, United States | Python, PyTorch | Nov 19, 2026 | [Apply](https://edbz.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/25016336) |
| Bose ✓ | Software Engineer Co-op | Software | US, MA - Framingham | LLMs | Nov 18, 2026 | [Apply](https://boseallaboutme.wd503.myworkdayjobs.com/Bose_Careers/job/US-MA---Framingham/Software-Engineer-Co-op_R29387) |
| Samsung | Intern, Architecture Research Engineer (MoE Placement for Serving at Scale) | Software | San Jose, California, United States | PyTorch, LLMs | Nov 18, 2026 | [Apply](https://job-boards.greenhouse.io/samsungsemiconductor/jobs/8208494003) |
| Emerson Electric | Software Engineering Intern | Software | Austin, TX, United States | Python, C#, TypeScript, React | Nov 17, 2026 | [Apply](https://hdjq.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1/job/26013632) |
| Falcomm | AI/ML Software Engineer Graduate Intern - AI/CAD Integration 🇺🇸 | Data & ML/AI | Atlanta, Georgia, United States | Python, Bash, PyTorch, TensorFlow | Nov 17, 2026 | [Apply](https://apply.workable.com/falcomm/j/41F139E6F7/) |
| Falcomm | AI/ML Software Engineer Undergraduate Intern - AI/CAD Integration 🇺🇸 | Data & ML/AI | Atlanta, Georgia, United States | Python, Bash, PyTorch, TensorFlow | Nov 17, 2026 | [Apply](https://apply.workable.com/falcomm/j/64D0E86EFE/) |
| Minitab | Software Engineering Intern | Software | State College +2 more | Python, C++, C#, JavaScript | Nov 16, 2026 | [Apply](https://job-boards.greenhouse.io/minitab/jobs/8200708003) |
| Viavi Solutions ✓ | Software Engineering Co-op | Software | Germantown, MD USA | Python, C++, Bash, Linux | Nov 15, 2026 | [Apply](https://viavisolutions.wd1.myworkdayjobs.com/careers/job/Germantown-MD-USA/Software-Engineering-Co-op_260005308-1) |
| Northwell Health ✓ | Emerging Technology & AI Internship | Data & ML/AI | New Hyde Park, Nassau, United States | No skills listed | Nov 15, 2026 | [Apply](https://eppr.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_2/job/203746) |
| Atalanta | Software Engineer Intern 🇺🇸 | Software | Washington D.C. | Python, Rust, TypeScript, LLMs | Nov 13, 2026 | [Apply](https://jobs.ashbyhq.com/atalanta/52011b21-df9a-4304-81a9-005a79f55335) |
| Daimler Truck | IT Developer Analyst Intern | Software | Mount Holly, NC US | SQL, Snowflake, Tableau | Nov 13, 2026 | [Apply](https://dtna.wd5.myworkdayjobs.com/dtna_affiliate/job/Mount-Holly-NC-US/IT-Developer-Analyst-Intern_DT-20681-1) |
| Fresenius Medical Care | Analytics and AI Business Analyst Co-op | Data & ML/AI | Lawrence, MA, USA | No skills listed | Nov 13, 2026 | [Apply](https://freseniusmedicalcare.wd3.myworkdayjobs.com/fme/job/Lawrence-MA-USA/Analytics-and-AI-Business-Analyst-Co-op_R0277519) |
| Martin Marietta | Intern, Software Data Integration Engineer | Data & ML/AI | Raleigh, NC | Python, Java, C#, JavaScript | Nov 13, 2026 | [Apply](https://martinmarietta.wd5.myworkdayjobs.com/Martin_Marietta_Careers/job/Raleigh-NC/Intern--Software-Data-Integration-Engineer_JR024146) |
| WTW | Early Careers: Data Analyst Internship 🛂 | Data & ML/AI | New York, NY, United States | Python | Nov 13, 2026 | [Apply](https://eedu.fa.em3.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1003/job/202607277) |
| Valeo | Software Engineer Intern (Year-Round) | Software | Troy, MI | Python, C++, Linux | Nov 13, 2026 | [Apply](https://valeo.wd3.myworkdayjobs.com/valeo_jobs/job/Troy-MI/Software-Engineer-Intern--Year-Round-_REQ2026081794) |
| Bosch ✓ | AI Research Intern – Time Series Foundation Models | Data & ML/AI | Sunnyvale, California, United States | Python, PyTorch | Nov 12, 2026 | [Apply](https://jobs.smartrecruiters.com/BoschGroup/744000161339309) |
| Bask Health 🆁 | Machine Learning Engineering Intern | Data & ML/AI | United States +4 more | Python, SQL, PyTorch, TensorFlow | Nov 12, 2026 | [Apply](https://apply.workable.com/bask-health-1/j/71AEBBCADE/) |
| Argonne National Laboratory | Intern – Business Information Systems, Enterprise Software Solutions 🇺🇸 | Software | Lemont, IL USA | Python, Java, C#, JavaScript | Nov 12, 2026 | [Apply](https://argonne.wd1.myworkdayjobs.com/EDU_PUB/job/Lemont-IL-USA/Intern---Business-Information-Systems--Enterprise-Software-Solutions_423702) |
| Fresenius Medical Care | Agentic AI Analytics Co-op | Data & ML/AI | Lawrence, MA, USA | Python, Pandas, LLMs, AWS | Nov 12, 2026 | [Apply](https://freseniusmedicalcare.wd3.myworkdayjobs.com/fme/job/Lawrence-MA-USA/Agentic-AI-Analytics-Co-op_R0277797) |
| Bask Health 🆁 | Frontend Engineering Intern | Software | United States +4 more | TypeScript, JavaScript, React, Next.js | Nov 12, 2026 | [Apply](https://apply.workable.com/bask-health-1/j/9C2964C7CD/) |
| Arcesium ✓ | AI Transformation Intern | Data & ML/AI | New York | LLMs | Nov 11, 2026 | [Apply](https://job-boards.greenhouse.io/arcesiumllc/jobs/5257251007) |
| Leland | AI Education Intern | Data & ML/AI | Leland HQ - Lehi, UT | No skills listed | Nov 11, 2026 | [Apply](https://jobs.ashbyhq.com/leland/94347c0b-273b-4c17-9987-563912629633) |
| Toyota Research Institute ✓ | Future Product Innovation Research Intern, Human-AI Computational Design | Data & ML/AI | Los Altos, CA | No skills listed | Nov 11, 2026 | [Apply](https://jobs.lever.co/tri/ad346610-e4a6-4cd2-a357-11d731b136a2) |
| Austal USA | Cybersecurity Intern | Security | Mobile, AL | Linux | Nov 11, 2026 | [Apply](https://austalusa.wd1.myworkdayjobs.com/austal/job/Mobile-AL/Cybersecurity-Intern_R0012221) |
| Avav | Software Engineering Intern | Software | Lawrence, KS | Python, Java, C++, Bash | Nov 11, 2026 | [Apply](https://avav.wd1.myworkdayjobs.com/avav/job/Lawrence-KS/Software-Engineering-Intern_9360) |
| Bloom Energy ✓ | AI Solutions Engineer Intern 🛂 | Data & ML/AI | San Jose, California | Python, LLMs, Git | Nov 11, 2026 | [Apply](https://bloomenergy.wd1.myworkdayjobs.com/bloomenergycareers/job/San-Jose-California/AI-Solutions-Engineer-Intern_JR-25361) |
| Dow Chemical Company ✓ | Local College Co-op: Infrastructure Mapping & Data Quality (Michigan Operations) 🛂 | Data & ML/AI | Midland (MI, USA) | No skills listed | Nov 11, 2026 | [Apply](https://dow.wd1.myworkdayjobs.com/ExternalCareers/job/Midland-MI-USA/Local-College-Co-op--Infrastructure-Mapping---Data-Quality--Michigan-Operations-_R2069169) |
| HUB International | AI Engineering Intern | Data & ML/AI | Chicago, IL | Python, SQL, PyTorch, TensorFlow | Nov 11, 2026 | [Apply](https://hubinternational.wd1.myworkdayjobs.com/hubinternational/job/Chicago-IL/AI-Engineering-Intern_R0039470) |
| Minitab | Software Quality Engineer Intern | Software | State College +2 more | No skills listed | Nov 11, 2026 | [Apply](https://job-boards.greenhouse.io/minitab/jobs/8200698003) |
| Toyota Research Institute ✓ | Automated Driving Advanced Development Intern, Machine Learning Research | Data & ML/AI | Los Altos, CA | Python, PyTorch, LLMs, Computer Vision | Nov 11, 2026 | [Apply](https://jobs.lever.co/tri/da4b4832-36e7-4703-9841-c319efd6d495) |
| Bask Health 🆁 | Backend Engineering Intern | Software | United States +4 more | TypeScript, JavaScript, SQL, React | Nov 11, 2026 | [Apply](https://apply.workable.com/bask-health-1/j/98DB106D88/) |
| Bose ✓ | Digital Signal Processing ML Software Development Co-op | Data & ML/AI | US, MA - Framingham | Python, MATLAB | Nov 11, 2026 | [Apply](https://boseallaboutme.wd503.myworkdayjobs.com/Bose_Careers/job/US-MA---Framingham/Digital-Signal-Processing-ML-Software-Development-Co-op_R29372) |
| Rockwell Automation ✓ | Intern, Software Developer/Engineering 🛂 | Software | Mequon, Wisconsin, United States | C#, Angular, .NET | Nov 11, 2026 | [Apply](https://rockwellautomation.wd1.myworkdayjobs.com/External-Rockwell-Automation-Early-Careers/job/Mequon-Wisconsin-United-States/Intern--Software-Developer-Engineering_R26-8666-1) |
| Unisys ✓ | Software Engineer Intern | Software | Eagan, MN, United States of America | No skills listed | Nov 11, 2026 | [Apply](https://unisys.wd5.myworkdayjobs.com/External/job/Eagan-MN-United-States-of-America/Software-Engineer-Intern_REQ575421) |
| REGENT | Cybersecurity & IT Operations Intern (Summer) | Security | North Kingstown, Rhode Island, USA | Python, Linux | Nov 11, 2026 | [Apply](https://jobs.ashbyhq.com/REGENT/dfdbb28f-f289-45b9-a2e5-158d81b93524) |
| Judi Health | AI Solutions Intern | Data & ML/AI | New York, New York, United States | Python, JavaScript, SQL, LLMs | Nov 10, 2026 | [Apply](https://job-boards.greenhouse.io/judihealth/jobs/5477146008) |
| Global Payments | CyberSecurity Intern 🛂 | Security | COLUMBUS, GEORGIA | AWS, GCP | Nov 10, 2026 | [Apply](https://tsys.wd1.myworkdayjobs.com/TSYS/job/COLUMBUS-GEORGIA/CyberSecurity-Intern_R0077068) |
| REGENT | Embedded Software Engineering Intern (Summer) | Software | North Kingstown, Rhode Island, USA | Python, C++, Git | Nov 10, 2026 | [Apply](https://jobs.ashbyhq.com/REGENT/9f25824f-486e-4d3a-b444-116b474619d7) |
| Palantir ✓ | Software Engineer, Internship - Connectivity Platform and Product | Software | Denver, CO | Python, Java, TypeScript, GraphQL | Nov 10, 2026 | [Apply](https://jobs.lever.co/palantir/eb496d6a-a960-43d3-a09b-e3843052f54e) |
| Trimble ✓ | Software Engineering Intern 🛂 | Software | US - TN, Knoxville | Java, C++, C#, TypeScript | Nov 10, 2026 | [Apply](https://trimble.wd1.myworkdayjobs.com/TrimbleCareers/job/US---TN-Knoxville/Software-Engineering-Intern_R58120) |
| Celonis ✓ | Summernaut Program - AI & Management Consulting (Value Engineering) Summer Intern 🛂 | Data & ML/AI | Raleigh, US, North Carolina | Python, SQL, Tableau | Nov 10, 2026 | [Apply](https://job-boards.greenhouse.io/celonis/jobs/8198760003?gh_jid=8198760003) |
| REGENT | Mission Software Engineering Intern (Summer) | Software | North Kingstown, Rhode Island, USA | Python, C++, Linux, ROS | Nov 10, 2026 | [Apply](https://jobs.ashbyhq.com/REGENT/1da518a0-9030-48d1-a58c-15d1f88f0eaa) |
| Epic Games ✓ | AI Programmer Intern | Data & ML/AI | Cary,North Carolina,United States | Python, C++, PyTorch, TensorFlow | Nov 09, 2026 | [Apply](https://epicgames.com/careers/jobs/6251540004?gh_jid=6251540004) |
| ASML | Internship- Co-Op: AI Engineer _(3 openings)_ | Data & ML/AI | San Diego, CA, USA | Python, LLMs, Azure, Git | Nov 09, 2026 | [Apply](https://asml.wd3.myworkdayjobs.com/asmlext1/job/San-Diego-CA-USA/Internship--Co-Op--AI-Engineer_J-00355628) [#2](https://asml.wd3.myworkdayjobs.com/asmlext1/job/San-Diego-CA-USA/Internship--Co-Op--Data-Engineer_J-00355627) [#3](https://asml.wd3.myworkdayjobs.com/asmlext1/job/San-Diego-CA-USA/Internship-Co-Op--AI-Engineer_J-00355629) |
| Hewlett Packard Enterprise ✓ | Strategic Sourcing AI & Automation Intern | Data & ML/AI | Spring, Texas, United States of America | Python, SQL, LLMs, HTML/CSS | Nov 09, 2026 | [Apply](https://hpe.wd5.myworkdayjobs.com/Jobsathpe/job/Spring-Texas-United-States-of-America/Strategic-Sourcing-AI---Automation-Intern_1213039) |
| Trimble ✓ | Software Engineer Intern 🛂 | Software | US - OR, Lake Oswego | Java, C++, C#, TypeScript | Nov 09, 2026 | [Apply](https://trimble.wd1.myworkdayjobs.com/TrimbleCareers/job/US---OR-Lake-Oswego/Software-Engineer-Intern_R58171) |
| Lila Sciences | Co-op, Software, Applied AI Platform Engineer | Data & ML/AI | San Francisco, CA USA | Python, TypeScript, SQL, LLMs | Nov 09, 2026 | [Apply](https://job-boards.greenhouse.io/lilasciences/jobs/4472540009) |
| Sharp Electronics | Summer IT AI Intern 🛂 | Data & ML/AI | Montvale, New Jersey, United States | Python, LLMs | Nov 09, 2026 | [Apply](https://job-boards.greenhouse.io/sharpelectronics/jobs/4482958009) |
| Analog Devices ✓ | Machine Learning for Computational Sensing Research Intern | Data & ML/AI | US, MA, Boston | Python, PyTorch, TensorFlow | Nov 09, 2026 | [Apply](https://analogdevices.wd1.myworkdayjobs.com/External/job/US-MA-Boston/Machine-Learning-for-Computational-Sensing-Research-Intern_R268371) |
| Centene 🆁 | Social Media & AI Undergraduate Summer Intern | Data & ML/AI | Remote-CA | No skills listed | Nov 09, 2026 | [Apply](https://centene.wd5.myworkdayjobs.com/Centene_External/job/Remote-CA/Social-Media---AI-Undergraduate-Summer-Intern_1667859) |
| Parspec | Applied AI Engineer Intern | Data & ML/AI | Hybrid - San Mateo, California | No skills listed | Nov 06, 2026 | [Apply](https://jobs.ashbyhq.com/parspec/0a897c21-0df7-40ba-85f2-694bf6678504) |
| Leidos ✓ 🆁 | AI/Automation Development Intern - Assessment & Authorization 🇺🇸 | Data & ML/AI | 6314 Remote/Teleworker US | Python, JavaScript, SQL, Bash | Nov 06, 2026 | [Apply](https://leidos.wd5.myworkdayjobs.com/External/job/6314-RemoteTeleworker-US/AI-Automation-Development-Intern---Assessment---Authorization_R-00195319) |
| Niural | AI Product Operator Intern | Data & ML/AI | New York City | Python, TypeScript, JavaScript, SQL | Nov 06, 2026 | [Apply](https://jobs.ashbyhq.com/Niural/0daacf58-a15d-4c6f-bfa0-0fc069e4956e) |
| Globus Medical ✓ | Software COOP | Software | Methuen, MA | No skills listed | Nov 06, 2026 | [Apply](https://globusmedical.wd5.myworkdayjobs.com/GMED_Careers/job/Methuen-MA/Software-COOP_JR108063) |
| Voya Financial | Summer Intern – Renewable Energy Infrastructure Debt | Software | New York, NY | No skills listed | Nov 06, 2026 | [Apply](https://godirect.wd5.myworkdayjobs.com/voya_jobs/job/New-York-NY/Summer-Intern---Renewable-Energy-Infrastructure-Debt_JR0033386) |
| Hitachi Energy | Full Stack Developer Intern | Software | Dallas, Texas, United States | Python | Nov 06, 2026 | [Apply](https://hitachi.wd1.myworkdayjobs.com/hitachi/job/Dallas-Texas-United-States/Full-Stack-Developer-Intern_R0149426) |
| KLA ✓ | Software Intern | Software | Milpitas, CA | Python, Java, C++, C# | Nov 06, 2026 | [Apply](https://kla.wd1.myworkdayjobs.com/Search/job/Milpitas-CA/Software-Intern_2642954-1) |
| Oshkosh | Customer Support AI Intern | Data & ML/AI | McConnellsburg +2 more | Tableau | Nov 06, 2026 | [Apply](https://oshkoshcorporation.wd5.myworkdayjobs.com/Oshkosh/job/McConnellsburg-Pennsylvania-United-States/Customer-Support-Business-Analyst-Intern_R49501) |
| Hearst | Software Engineering Intern | Software | Carmel, IN, United States | AWS, Azure | Nov 05, 2026 | [Apply](https://job-boards.greenhouse.io/hearst/jobs/4466334009) |
| Palantir ✓ | Software Engineer, Internship - Sovereign AI Systems | Data & ML/AI | New York, NY | Python, Java, C++, Rust | Nov 05, 2026 | [Apply](https://jobs.lever.co/palantir/cd64bcd4-50bb-4aeb-a135-4e0487ffd312) |
| BorgWarner | Software Test Intern | Software | Auburn Hills - Michigan - USA | No skills listed | Nov 05, 2026 | [Apply](https://borgwarner.wd5.myworkdayjobs.com/BorgWarner_Careers/job/Auburn-Hills---Michigan---USA/Software-Test-Intern_R2026-4385-1) |
| Fresenius Medical Care | Embedded Software Co-Op | Software | Lawrence, MA, USA | No skills listed | Nov 05, 2026 | [Apply](https://freseniusmedicalcare.wd3.myworkdayjobs.com/fme/job/Lawrence-MA-USA/Embedded-Software-Co-Op_R0273960) |
| Little Caesars Enterprises | Intern, AI IT | Data & ML/AI | Detroit, MI | No skills listed | Nov 05, 2026 | [Apply](https://ilitch.wd5.myworkdayjobs.com/lc/job/Detroit-MI/Intern--AI-IT_R9675) |
| Little Caesars Enterprises | Intern, Cyber IT | Security | Detroit, MI | No skills listed | Nov 05, 2026 | [Apply](https://ilitch.wd5.myworkdayjobs.com/lc/job/Detroit-MI/Intern--Cyber-IT_R9672) |
| Little Caesars Enterprises | Intern, Cyber Security | Security | Detroit, MI | No skills listed | Nov 05, 2026 | [Apply](https://ilitch.wd5.myworkdayjobs.com/lc/job/Detroit-MI/Intern--Cyber-Security_R9669) |
| Markel Group, Inc. | Markel AI Automation Intern 🛂 | Data & ML/AI | Woodland Hills CA | Python, JavaScript, LLMs, Databricks | Nov 05, 2026 | [Apply](https://markelcorp.wd5.myworkdayjobs.com/GlobalCareers/job/Woodland-Hills-CA/Markel-AI-Automation-Intern_R0024277) |
| Palantir ✓ | Software Engineer, Internship - Connectivity Platform and Product | Software | New York, NY | Python, Java, TypeScript, GraphQL | Nov 04, 2026 | [Apply](https://jobs.lever.co/palantir/130ee501-bd22-4d44-b651-39581ef97743) |
| ASML | Internship -  Machine Learning and image-based EUV system setup | Data & ML/AI | San Diego, CA, USA | Python | Nov 04, 2026 | [Apply](https://asml.wd3.myworkdayjobs.com/asmlext1/job/San-Diego-CA-USA/Internship----Machine-Learning-and-image-based-EUV-system-setup_J-00356567) |
| Booz Allen | University, AI RAN Telecommunications Engineer Intern | Data & ML/AI | McLean, VA | Python, C++, MATLAB | Nov 04, 2026 | [Apply](https://bah.wd1.myworkdayjobs.com/bah_jobs/job/McLean-VA/University--AI-RAN-Telecommunications-Engineer-Intern_R0253024) |
| Constellation Brands | Intern, AI & Automation Engineering | Data & ML/AI | Rochester, New York | Python, SQL, LLMs | Nov 04, 2026 | [Apply](https://cbrands.wd5.myworkdayjobs.com/CBI_External_Careers/job/Rochester-New-York/Intern--AI---Automation-Engineering_R-41655) |
| Nexthink | Software Engineer (Intern) | Software | Madrid, MD, International (ES) (Hybrid) | Java, Kubernetes, Kafka | Nov 04, 2026 | [Apply](https://jobs.smartrecruiters.com/Nexthink/744000159632929) |
| BorgWarner | Software Engineering Intern (Year-Round) | Software | Auburn Hills - Michigan - USA | MATLAB | Nov 04, 2026 | [Apply](https://borgwarner.wd5.myworkdayjobs.com/BorgWarner_Careers/job/Auburn-Hills---Michigan---USA/Software-Engineering-Intern--Year-Round-_R2026-2448-1) |
| Microchip Technology ✓ | Intern (Data Analyst) | Data & ML/AI | OR - Gresham | Python, Java, C#, SQL | Nov 04, 2026 | [Apply](https://microchiphr.wd5.myworkdayjobs.com/external/job/OR---Gresham/Intern--Data-Analyst-_R4441-26) |
| USAFacts | AI Product Intern | Data & ML/AI | Bellevue, WA | Python, LLMs | Nov 03, 2026 | [Apply](https://job-boards.greenhouse.io/usafacts/jobs/4478239009) |
| ASML | Internship- Business Systems AI | Data & ML/AI | San Diego, CA, USA | No skills listed | Nov 03, 2026 | [Apply](https://asml.wd3.myworkdayjobs.com/asmlext1/job/San-Diego-CA-USA/Internship--Business-Systems-AI_J-00355737) |
| onepot | Research Intern, Machine Learning | Data & ML/AI | South San Francisco, CA | PyTorch, LLMs | Nov 03, 2026 | [Apply](https://jobs.ashbyhq.com/onepot/5116ee20-adfa-4177-b120-e3f48354e7e8) |
| Nexthink | Java Software Engineer (Intern) | Software | Madrid, MD, International (ES) (Hybrid) | Java, Kubernetes, Kafka | Nov 03, 2026 | [Apply](https://jobs.smartrecruiters.com/Nexthink/744000159392102) |
| KLA ✓ | Machine Learning Engineer Intern | Data & ML/AI | Milpitas, CA | Python, PyTorch | Nov 03, 2026 | [Apply](https://kla.wd1.myworkdayjobs.com/Search/job/Milpitas-CA/Product-Development-Engineering-Intern_2641562-1) |
| Base Power | Software Engineering Intern | Software | Austin, TX | TypeScript, React | Sep 14, 2026 | [Apply](https://jobs.ashbyhq.com/base-power/5353ea33-57d4-46fa-9a96-e392a3f841bc) |
| Base Power | Quantitative Developer Intern | Quant | Austin, TX | Python, SQL | Sep 14, 2026 | [Apply](https://jobs.ashbyhq.com/base-power/b6b2332e-1226-4575-b2c9-9e5258f2540e) |
| Ninjaholdings | Software Engineer Intern | Software | Chicago, IL | No skills listed | Sep 09, 2026 | [Apply](https://ninjaholdings.breezy.hr/p/23a015fea536-software-engineer-intern) |
| Ancestry | Software Engineer – Observability, Co-op | Software | Draper, Utah | Python, Java, TypeScript, JavaScript | Aug 26, 2026 | [Apply](https://ancestry.wd501.myworkdayjobs.com/Careers/job/Draper-Utah/Software-Engineer---Observability--Co-op_R003434) |
| Crowe ✓ | Data Analytics Developer Intern | Data & ML/AI | Chicago IL USA | SQL, Azure, Tableau | Aug 14, 2026 | [Apply](https://crowe.wd12.myworkdayjobs.com/external_careers/job/Chicago-IL-USA/Data-Analytics-Developer-Intern_R-71041) |
| Crowe ✓ | AI Engineering Intern | Data & ML/AI | Chicago IL USA | Python, PyTorch, TensorFlow, LLMs | Aug 13, 2026 | [Apply](https://crowe.wd12.myworkdayjobs.com/external_careers/job/Chicago-IL-USA/AI-Engineering-Intern_R-51782) |

<a id="drop-radar"></a>

## 📅 Drop Radar — when companies usually post for Summer 2027

Stop refreshing career pages. 🎯 = the employer's **own posted date**, read from their careers API. (We may have discovered the role after it went live — the date is the employer's, not our discovery time.) The rest are typical opening **months**, hand-checked against each company's careers page and public recruiting guides. ✅ = already live in the list above.

> **Heads up:** companies trend *earlier* every cycle, and "~Aug" is a month, not a day. Treat "expected" as when to **start watching**, and "rolling" companies as worth checking year-round.

| Company | Typical opening | Expected this cycle | Status |
|---|---|---|---|
| Ramp | ~Dec | ~Dec · any day now | ⏳ waiting |
| Two Sigma | ~Dec | ~Dec · any day now | ⏳ waiting |
| Apple | rolling | year-round | ⏳ waiting |
| Jump Trading | rolling | year-round | ⏳ waiting |
| Microsoft | rolling | year-round | ⏳ waiting |
| Millennium | rolling | year-round | ⏳ waiting |
| Palantir | rolling | year-round | ⏳ waiting |
| 🎯 Databricks | Aug 04 | dropped Aug 04 | ✅ [open now](https://databricks.com/company/careers/open-positions/job?gh_jid=6865687002) |
| 🎯 Perpay | Sep 12 | dropped Sep 12 | ✅ [open now](https://job-boards.greenhouse.io/perpay/jobs/4076988007) |
| 🎯 Point72 | Aug 15 | dropped Aug 15 | ✅ [open now](https://boards.greenhouse.io/point72/jobs/7297642002?gh_jid=7297642002) |
| 🎯 Ellipsis Labs | Mar 26 | dropped Mar 26 | ✅ [open now](https://jobs.ashbyhq.com/ellipsislabs/02136b22-35b1-4b3d-8bef-567c3380a849) |
| 🎯 Amazon | May 13 | dropped May 13 | ✅ [open now](https://www.amazon.jobs/en/jobs/10517567/software-development-engineer-intern-annapurna-labs-2027) |
| 🎯 InfiniteQuant | May 29 | dropped May 29 | ✅ [open now](https://jobs.smartrecruiters.com/InfiniteQuant/744000147163879) |
| 🎯 Anduril | Jun 10 | dropped Jun 10 | ✅ [open now](https://boards.greenhouse.io/andurilindustries/jobs/5148079007?gh_jid=5148079007) |
| 🎯 Voloridge | Jun 11 | dropped Jun 11 | ✅ [open now](https://job-boards.greenhouse.io/voloridgeinvestmentmanagement/jobs/4226247009) |
| 🎯 Glean | Sep 03 | dropped Sep 03 · closed | 🗓️ dropped |
| 🎯 Vatic Investments | Sep 04 | dropped Sep 04 · closed | 🗓️ dropped |
| 🎯 Virtu Financial | Sep 12 | dropped Sep 12 · closed | 🗓️ dropped |
| 🎯 Walleye Capital | Jun 01 | dropped Jun 01 · closed | 🗓️ dropped |

_561 companies on the [full radar](https://ethanchen5291.github.io/internship-alerts/#radar). **460** dated from our own live observations 🎯 (this grows every cycle). "~Aug" = hand-verified typical month, not a promise of the day; "rolling" = posts year-round; "waiting" = not seen in our tracked feeds yet, not a guarantee it isn't out somewhere else._

<details>
<summary><strong>Recently closed</strong> — 40 roles that left the list in the last 14 days</summary>

_Why each one left is in the last column, because the two reasons carry different evidence. **Gone from feed** = two consecutive complete reads of the employer's board no longer returned it (strong, but not the employer telling us directly). **Out of scope** = still posted, but it no longer passes our filters — our call, not theirs. **Not recorded** = closed before we started tracking the reason._

| Company | Role | Cycle | Closed | Why |
|---|---|---|---|---|
| Coinbase | Software Engineer Intern | Summer 2027 | 2026-12-18 | gone from feed |
| Quantiq | Software Developer Internship (Summer 2027) | Summer 2027 | 2026-12-18 | gone from feed |
| Rippling | Machine Learning Software Engineer Intern - Summer 2027 | Summer 2027 | 2026-12-18 | gone from feed |
| Xantium | Quantitative Researcher Intern | Summer 2027 | 2026-12-18 | out of scope |
| Affirm | Software Engineer Intern - Machine Learning (Summer 2027), Early Career | Summer 2027 | 2026-12-18 | gone from feed |
| Scale AI | Software Engineering Intern (Summer 2027) | Summer 2027 | 2026-12-18 | gone from feed |
| Smartsheet | Software Engineering Internship - Table Team | Summer 2027 | 2026-12-18 | gone from feed |
| Ralliant | Software Engineering Intern (Summer 2027) | Summer 2027 | 2026-12-18 | gone from feed |
| Atlassian | Security Engineer Intern, 2027 Summer U.S. | Summer 2027 | 2026-12-17 | gone from feed |
| Atlassian | Machine Learning Intern, 2027 Summer U.S. | Summer 2027 | 2026-12-17 | gone from feed |
| Atlassian | Data Engineer Intern, 2027 Summer U.S. | Summer 2027 | 2026-12-17 | gone from feed |
| Atlassian | AI Demand Intelligence Intern, 2027 Summer U.S. | Summer 2027 | 2026-12-17 | gone from feed |
| Atlassian | Financial Data Analyst Intern, 2027 Summer U.S. | Summer 2027 | 2026-12-17 | gone from feed |
| Ralliant | Software Engineering Intern (Summer 2027) | Summer 2027 | 2026-12-17 | gone from feed |
| Schonfeld | 2027 Platform Engineering Intern | Summer 2027 | 2026-12-17 | out of scope |
| Podium Automation | Software Engineer Intern (Summer 2027) | Summer 2027 | 2026-12-17 | gone from feed |
| KnowBe4 | Software Engineer Summer Internship | Summer 2027 | 2026-12-17 | gone from feed |
| JPMorganChase | 2027 AI Research Associate Program - Internship | Summer 2027 | 2026-12-17 | out of scope |
| Amplify | Summer 2027: Software Engineering Intern | Summer 2027 | 2026-12-16 | gone from feed |
| Amplify | Summer 2027: AI Scientist Intern | Summer 2027 | 2026-12-16 | gone from feed |
| Shield AI | 2027 Summer Intern - Software Engineering - 5815 | Summer 2027 | 2026-12-16 | gone from feed |
| Arc | Software Engineering Intern | Summer 2027 | 2026-12-16 | gone from feed |
| APEX Analytix | Data Analyst Intern (Summer 2027) | Summer 2027 | 2026-12-16 | gone from feed |
| Vertex Pharmaceuticals | Summer Intern 2027, Digital Pathology and AI Validation | Summer 2027 | 2026-12-16 | gone from feed |
| MongoDB | 2027 - Software Engineering Intern, AMER | Summer 2027 | 2026-12-16 | out of scope |
| Akuna Capital | Quantitative Research Intern, Summer 2027 | Summer 2027 | 2026-12-16 | gone from feed |
| Veolia | SAP & ServiceNow AI Automation Intern | Summer 2027 | 2026-12-16 | gone from feed |
| AbbVie | 2027 Global Patient Safety Advanced Capabilities & AI Acceleration Intern | Summer 2027 | 2026-12-16 | out of scope |
| Mercury | Software Engineering Intern - Summer 2027 | Summer 2027 | 2026-12-15 | gone from feed |
| Ralliant | Software Architecture Intern (Summer 2027) | Summer 2027 | 2026-12-15 | gone from feed |
| Intuitive Surgical | AI/ML Engineer Intern | Summer 2027 | 2026-12-15 | gone from feed |
| Intuitive Surgical | AI/ML Engineer Intern | Summer 2027 | 2026-12-15 | gone from feed |
| ENFOS | Software Engineer Intern (Summer 2027) | Summer 2027 | 2026-12-15 | gone from feed |
| Qube Research & Technologies | 2027 Internship – Security Engineer | Summer 2027 | 2026-12-15 | out of scope |
| Bedrock Robotics | 2027 Internship Onboard Infrastructure Engineer, ML Inference | Summer 2027 | 2026-12-14 | out of scope |
| Western Alliance | Summer 2027 Internship - Columbus, OH - Platform Engineering | Summer 2027 | 2026-12-13 | gone from feed |
| The Voleon Group | Software Engineer Intern - (Summer 2027) | Summer 2027 | 2026-12-13 | gone from feed |
| Piper Sandler | 2027 Summer Internship Program – AI & Data Engineering | Summer 2027 | 2026-12-13 | gone from feed |
| Amazon | Software Development Engineer Intern - Artificial General Intelligence (Summer 2027) | Summer 2027 | 2026-12-12 | gone from feed |
| Anduril | 2027 Finance Data Analyst Intern | Summer 2027 | 2026-12-12 | out of scope |

</details>

---

## Hiring timeline

Internships posted per week, from each role's real published date - redrawn automatically on every run. When this line takes off, recruiting season is open:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/trends-dark.svg">
  <img alt="Internships posted per week, drawn from real published dates" src="docs/trends-light.svg">
</picture>

## How it stays current

A small Python engine reads public company hiring feeds directly, keeps the roles that match the scope above, de-duplicates across sources, records each role's published date once (so it never shifts), and regenerates this page through GitHub Actions. It polls every company concurrently (async) with retry/backoff and per-host rate limits. The full source is in this repo.

_Engine (last run): 3,455 of 5,737 registered boards returned successfully across 16 ATS platforms (97% of boards attempted, 60% of the full registry) · completed in 151.4s · 121 board(s) returned a capped result set, so their roles were not eligible to be closed this run · employer or source-derived date on 99% of open roles._

## How this list is built

[METHODOLOGY.md](METHODOLOGY.md) documents exactly what every label claims — what separates a stated cycle from an inferred one, what the ✓ H-1B badge does and doesn't mean, how a role gets closed, and which limitations are known. Anything on this page that doesn't match the code is a bug worth reporting.

## Contributing

Adding a company takes one line, see [CONTRIBUTING.md](CONTRIBUTING.md), or just [open a request](../../issues/new?template=add-company.yml) with the board URL. **Spotted something wrong?** [Report the exact field](../../issues/new?template=wrong-data.yml) — wrong country, wrong cycle, closed role, bad sponsorship flag. Those reports usually fix a rule, which fixes every other role too.

Also here: [PRIVACY.md](PRIVACY.md) (nothing about you is collected here) · [SECURITY.md](SECURITY.md) · [ARCHITECTURE.md](ARCHITECTURE.md) · [ROADMAP.md](ROADMAP.md) · [MIT licensed](LICENSE).

## Credits

Maintained by [Ethan Chen](https://github.com/EthanChen5291). The core engine (connectors, cycle classifier, dashboard and Drop Radar) was created by [Shah Zain](https://github.com/zshah101) in the open-source [Automated List of Tech Internships](https://github.com/zshah101/Automated-List-Of-Summer-2027-and-Fall-2026-Tech-Internships), with contributions from Himesh Ahuja, and is used here under its MIT license.

This edition adds instant personal email alerts, a big-company fast lane that checks Google, Apple, Amazon, Atlassian and others every few minutes, Google / Apple / Atlassian / Microsoft connectors, underclassman program alerts, resume tailoring for each role, and competition and eligibility estimates.

## Note on dates

The **Posted** column shows when a role was published, with the newest at the top. I pull the posting date straight from each job portal, but a lot of them don't expose one publicly, so those rows show a dash (—) for now instead of a guessed date. The ones that do publish a date are dated. Know the real date for a dashed role? Open a PR and I'll merge it.

Roles can close at any time, so always confirm on the company's own site before applying.
