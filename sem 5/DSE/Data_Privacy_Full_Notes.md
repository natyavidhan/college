# Data Privacy: Full Notes (the long version)

DSE · B.Sc. (Hons) Computer Science · Sem V · paper code 2343010010

**Short version you can finish in 60 minutes:** [Data_Privacy_Study_Guide.md](Data_Privacy_Study_Guide.md). Use this file when an answer needs more detail, or for the practical code.

Built from your two viva sheets, `guidelines.pdf` (DU, 30-07-2024) and the two 2025 papers in `PYQs/`.

> **How to read this:** every topic has the same shape.
> 🧠 the idea in one line → 📌 what to know → ⭐ what a 2025 paper asked, with a ready answer.
> ⚠️ = trap · *(extra)* = skip if short on time · tick the boxes in **Progress** as you go.

---

## ⏱️ The exam in 15 seconds

- **3 hours · 90 marks**
- **Section A (compulsory):** Q1 = 10 short parts × 3 marks → one-liners from every unit
- **Section B:** do **4 of 5** questions, 15 marks each (a 7 + an 8) → the same big topics keep coming back

## 🗺️ The 4 units (from the guidelines)

| Unit | Topics | Hours | Read from |
|---|---|---|---|
| 🟦 1 | What privacy is, history, sensitive data, laws | **20** | Venkataramanan Ch 1 (to §1.2) · Jarmul Ch 1 (to p. 8) · Stallings §2.1, §3.4, §14.1–14.4 · **DPDP Act 2023 (whole)** |
| 🟧 2 | Attacks, breaches, cryptography | 12 | Stallings Ch 1 (to §1.11) |
| 🟩 3 | Harms of collecting/using data + anonymization | 8 | Leenes Ch 3 §II (Roger Taylor, *No Privacy without Transparency*) · Venkataramanan Ch 1 §1.4–1.7 |
| 🟪 4 | Surveillance, ethics, bias | 5 | Leenes Ch 3 §III–IV (same Taylor chapter) |

## 🔥 Only 1 hour? Do these (asked in **both** 2025 papers)

1. CIA triad + authenticity + accountability → **2.1**
2. Active vs passive attacks → **2.2**
3. Stakeholders of data privacy → **1.1**
4. "Is this PII?" → **1.3**
5. Model surveillance system (5 steps) → **4.1**
6. Digital signatures → **2.9**
7. DPDP Act → **1.6**
8. Anonymization: why, the trade-off, challenges → **3.2–3.5**

## ✅ Progress

- [ ] 1.1 What data privacy is
- [ ] 1.2 History
- [ ] 1.3 Sensitive data & PII
- [ ] 1.4 Laws overview
- [ ] 1.5 GDPR
- [ ] 1.6 DPDP Act 2023
- [ ] 2.1 CIA + authenticity + accountability
- [ ] 2.2 Threats & attacks
- [ ] 2.3 Security services
- [ ] 2.4 Breaches
- [ ] 2.5 Crypto basics
- [ ] 2.6 Symmetric
- [ ] 2.7 Asymmetric
- [ ] 2.8 Hashing
- [ ] 2.9 Digital signatures
- [ ] 2.10 Certificates & PKI
- [ ] 3.1 Harms
- [ ] 3.2 Anonymization intro
- [ ] 3.3 Methods of protecting data
- [ ] 3.4 Techniques
- [ ] 3.5 Challenges
- [ ] 4.1 Surveillance
- [ ] 4.2 Ethics
- [ ] 4.3 Bias
- [ ] Practicals
- [ ] Last-minute sheet

---

# 🟦 UNIT 1 · Intro to data privacy + privacy laws (20 h, the biggest unit)

## 1.1 What data privacy is ⭐⭐

> 🧠 Privacy = **control** over data about you. Not secrecy: *what* is collected, *who* collects it, *why*, and *who else* gets it.

📌 **Definition (write this):** Data privacy is a person's right to control what personal data about them is collected and stored, by whom, for what purpose, and to whom it is disclosed.

📌 **Why it matters**
- Companies (banks, hospitals, telecom, retail) hold huge amounts of customer data. It's valuable for analysis…
- …but it holds **PII**. A leak means fines, lawsuits, lost trust and lost customers.
- Laws force protection: GDPR (EU), HIPAA (US health), DPDP Act (India).

📌 **The whole subject in one line:** companies must **share** data (analysis, testing, outsourcing) without **exposing** people, so they cut the link between *who* and *what*.

📌 **Stakeholders** ⭐ (8 marks in both papers). Example: a hospital.

| Stakeholder | Role | Hospital example |
|---|---|---|
| Company | holds the data; legally responsible for protecting it | the hospital |
| Customer / record owner | the person the data is about | the patient |
| Government | makes and enforces privacy laws | DPDP Board |
| Data anonymizer | anonymizes data before it is shared | the hospital's privacy team |
| Data analyst | mines **anonymized** data for patterns | a pharma researcher |
| Tester | needs realistic test data, so gets anonymized copies | team testing the billing app |
| Business operations employee | works on **live** data, often in an outsourced BPO; sees it masked at run time | call-centre agent sees `XXXX-XXXX-1234` |
| Adversary / data snooper | tries to steal data or re-identify people (outsider or insider) | hacker; nosy employee |

⭐ **2025:** "Define data privacy and explain the role of all stakeholders with an example" (8) → the definition + this table.

📌 **Privacy vs anonymity** ⭐ (3)

| | Identity | Sensitive fact |
|---|---|---|
| **Privacy** | known | hidden |
| **Anonymity** | hidden | known |

- Privacy: "Riya is a patient here, but the diagnosis is hidden."
- Anonymity: "Someone in this ward has diabetes, but you can't tell who."
- Book line (write it): *with privacy we know the person's identity but not the personal fact; with anonymity we know the fact but not the person's identity.* They're **two sides of the same coin**.

📌 **Privacy vs security** ⭐ (8)

| | Security | Privacy |
|---|---|---|
| Asks | **how** do we protect the data? | **should** we use it at all, and for what? |
| Protects | the data and systems | the person |
| Covers | unauthorised access | unauthorised access **and** harmful *authorised* use |
| Example | encrypt the patient database | don't reuse patient data for marketing |

- One line: **security protects data; privacy protects people.**
- You can be fully secure and still break privacy: an encrypted database used for a purpose the patient never agreed to.

📌 **Same five words, different meanings** (Stallings Table 2.1; use it for the 8-mark version)

| Objective | In security | In privacy |
|---|---|---|
| Accountability | trace who did what to the data | trace where PII was disclosed |
| Integrity | data isn't corrupted | wrong PII isn't used to judge someone |
| Aggregation | judge how sensitive combined data is | don't create new PII by combining data, unless allowed |
| Confidentiality | no unauthorised access | disclose PII only for the purpose it was collected for |
| Destruction | deleted data can't be recovered | delete PII once its purpose is over |

📌 **Privacy by Design (PbD)** ⭐ (3: "goal of PbD in PII")
- **Goal:** build privacy in **from the start**, so PII is protected **by default** for its whole life (collection → deletion), with nothing for the user to switch on. Not bolted on after a breach.
- **7 principles** (Cavoukian). Mnemonic: **P**lease **D**on't **E**ver **F**orget **E**very **V**isitor's **R**ights
  1. **P**roactive, not reactive (prevent, don't repair)
  2. Privacy as the **D**efault
  3. Privacy **E**mbedded into the design
  4. **F**ull functionality: positive-sum, privacy *and* features
  5. **E**nd-to-end security across the whole life cycle
  6. **V**isibility and transparency
  7. **R**espect for user privacy (user-centric)

## 1.2 History of privacy ⭐

> 🧠 Each new technology created a new privacy problem, and then a new rule.

| Year | What happened | Why it matters |
|---|---|---|
| 1890 | Warren & Brandeis, *The Right to Privacy* (Harvard Law Review) | privacy = **"the right to be let alone"**; triggered by instant cameras and gossip newspapers |
| 1960 | Prosser | 4 privacy wrongs: intrusion · public disclosure of private facts · false light · using someone's name/likeness |
| 1973 | US HEW report | **FIPPs**: the first rules for computer records (5 principles) |
| 1980 | OECD Guidelines | 8 principles every later law copies (below) |
| 1995 | EU Directive 95/46/EC | the EU's first data-protection law |
| 2017 | India: *K.S. Puttaswamy v. Union of India* | 9 judges, unanimous: privacy is a **fundamental right** (Article 21) |
| 2018 | GDPR applies | today's global benchmark |
| 2023 | India: DPDP Act | India's first full data-protection law |

- **OECD's 8:** collection limitation · data quality · purpose specification · use limitation · security safeguards · openness · individual participation · accountability.
- **Puttaswamy test** (when may the State invade privacy?): there is a **law** · it has a **legitimate aim** · it is **proportionate**.

⭐ **2025:** "Explain the Right to Privacy and its relevance in the digital age" (3) →
- **Concept:** the right to be let alone + the right to control information about yourself. In India it's a fundamental right (Puttaswamy, 2017).
- **Digital age:** phones, apps, CCTV and AI constantly collect data and **predict** things about us; one breach or bad profile can hit millions at once. So privacy now means control over our data, enforced by laws like GDPR and the DPDP Act.

## 1.3 Types of sensitive data (PII) ⭐⭐

> 🧠 If data can point to you, alone or combined with other data, it's personal data.

📌 **PII** (NIST, in Stallings): any information about a person that
1. can **distinguish or trace** who they are, or
2. is **linked or linkable** to them.

- distinguish = single you out (name, Aadhaar, fingerprint)
- trace = follow what you did (logs, location history)
- linked = already joined to you · linkable = *could* be joined using other data

📌 **Personal data** (GDPR): any information about an identified or identifiable living person, including **online identifiers** (IP address, cookie ID, device ID). Broader than PII.

📌 **Sensitive PII:** causes harm, embarrassment or unfairness if leaked: Aadhaar/SSN, date of birth, biometrics, health, finances, card numbers, passport, criminal record, mother's maiden name.
⚠️ **Context decides.** A list of people at a public meeting isn't sensitive; a list of undercover police officers is.

📌 **Jarmul's 3 buckets.** Data governance (people + process + technology) starts by finding the sensitive data, and that search is never perfect.
1. **PII:** direct identifiers (name, email, phone, IP, ID numbers, biometrics)
2. **Person-related data:** about you but not directly identifying (interests, location, behaviour). It can still identify you by **inference**: Facebook likes can predict politics or sexual orientation.
3. **Proprietary / confidential data:** sensitive for business reasons (trade secrets, contracts)

📌 **EI / QI / SD / NSD** ⭐ (Venkataramanan; the most useful split in the course)

| Type | Means | Book examples |
|---|---|---|
| **EI**: explicit identifier | names the person directly | name, SSN (≈ Aadhaar), insurance ID, passport, driving licence |
| **QI**: quasi-identifier | harmless alone, identifying in combination; often public | age, DOB, gender, address/ZIP, **phone number, email ID** |
| **SD**: sensitive data | the private fact you protect | health issues, financial status, salary |
| **NSD**: non-sensitive data | everything else; harmless here | (the book gives no examples) |

- ⚠️ The book puts **email and phone under QI**, but adds that they're "difficult to classify into EI or QI". In an answer, say which you picked and why.
- Famous number: **ZIP code + DOB + gender** uniquely identify **83%** of the US population (the book's figure; Sweeney's original paper says 87%). That's why QIs are dangerous.

⭐ **2025** (7): "Classify Email ID, Income level, Gender, Voter ID; why anonymize QI and SD before sharing; two ways to anonymize QIs" →
- Email ID → **QI** (the book's list; add that it's unique, so you could argue EI) · Voter ID → **EI** (a government ID, like a passport) · Gender → **QI** · Income level → **SD**
- **Why:** QIs are public (voter lists, social media). An attacker can **join** them with another dataset, re-identify people and learn their SD. Sweeney found a US governor's medical record this way.
- **Two methods for QIs:** **generalization** (age 23 → 20–30; pincode 110021 → 1100\*\*) and **perturbation** (add small random noise). Also suppression and swapping.

⭐ **2025: "Is it PII? Justify"** (both papers)

| Item | PII? | Why |
|---|---|---|
| Date of birth | ✅ (QI) | identifies you combined with gender + pincode |
| Device ID | ✅ | a unique ID that tracks one device, so one person |
| Public job title | ❌ alone | many people share it. ✅ if unique ("CEO of Infosys") or linked to other data |
| Name + address | ✅ | identifies directly |
| IP address | ✅ | linkable to a subscriber/device; GDPR counts it as personal data |
| Social media account info | ✅ | the handle/profile points to a person |
| Anonymous survey data | ❌ if truly anonymous | no identifiers, can't be linked. ⚠️ tiny groups or free text can still re-identify |

- **Why protect PII?** identity theft, fraud, discrimination, stalking, reputational harm; for the company: fines and lost trust.

📌 **GDPR special categories** (extra-sensitive): racial/ethnic origin · political opinions · religious/philosophical beliefs · trade-union membership · genetic data · biometric data (for ID) · health · sex life/sexual orientation. Processing them is banned unless an exception applies (e.g. explicit consent). The DPDP Act has **no** special categories: all personal data is treated the same.

## 1.4 Privacy laws: the big picture

> 🧠 Privacy rules come from **laws** (must follow), **standards** (ISO etc.; voluntary or in contracts) and **best practices**.

- **EU:** one big law, the **GDPR**.
- **USA:** no single law, one per sector: **HIPAA** (health) · **FERPA** (student records) · **GLBA** (banks) · **COPPA** (children under 13 online) · **Privacy Act 1974** (federal agencies) · **CCPA** (California consumers).
- **India:** the **DPDP Act 2023**.

## 1.5 GDPR (EU) ⭐⭐

> 🧠 The EU's privacy law. It applies to anyone in the world who handles data of people in the EU.

📌 **Basics:** Regulation (EU) **2016/679** · applies from **25 May 2018** · replaced Directive 95/46/EC · **99 articles, 11 chapters, 173 recitals**.
- A **regulation** binds every EU country directly; a **directive** needs each country to pass its own law.
- **Article** = the binding rule; **recital** = explanation that helps interpret it.

📌 **Key terms** ⭐ (2025: natural person, legal person, data subject)

| Term | Meaning |
|---|---|
| Natural person | a living human being |
| Legal person | an organisation the law treats as a person (company, NGO). GDPR doesn't protect *its* data |
| Data subject | the identified or identifiable natural person the data is about |
| Personal data | any information about a data subject |
| Processing | anything done to data: collect, store, use, share, delete |
| Controller | decides **why and how** data is processed |
| Processor | processes **on behalf of** the controller |
| Third party | anyone else |
| Supervisory authority | the country's regulator |

Example: Riya (natural person, data subject) → CityCare Hospital Ltd (legal person, controller) → its cloud provider (processor).

📌 **Objectives** ⭐ (8, together with the DPO)
1. Protect people's fundamental rights, especially the right to protection of their personal data.
2. Let personal data move freely within the EU under one set of rules.
3. Give people control over their own data.
4. One consistent, high level of protection in every EU country (no patchwork of national laws).
5. A strong framework backed by strong enforcement, with legal certainty for people, businesses and governments.

📌 **Scope**
- **What:** automated processing, or paper records kept in a filing system. **Not:** purely personal/household use, national security, police work (a separate law covers it).
- **Where:** (a) organisations based in the EU; (b) organisations outside the EU that offer goods/services to people in the EU or monitor their behaviour.

📌 **7 principles** (Article 5). Mnemonic: **L**azy **P**eople **D**on't **A**lways **S**tudy **I**n **A**dvance
**L**awfulness, fairness & transparency · **P**urpose limitation · **D**ata minimisation · **A**ccuracy · **S**torage limitation · **I**ntegrity & confidentiality · **A**ccountability (you must be able to prove compliance)

📌 **6 lawful bases** (Article 6; you need at least one): consent · contract · legal obligation · vital interests (saving a life) · public task · legitimate interests.
⚠️ Consent is only **one of six**.

> *Everything below in 1.5 is beyond the guidelines' GDPR sections, but the 2025 papers asked it.*

📌 **8 rights of the data subject:** be informed · access · rectification · erasure · restrict processing · data portability · object · not be subject to purely automated decisions (incl. profiling).

📌 **Right to be forgotten** (erasure, Article 17) ⭐ (3). You can demand deletion when:
1. the data is no longer needed for its purpose
2. you withdraw consent (and nothing else justifies keeping it)
3. you object and there's no overriding reason (or it's direct marketing)
4. it was processed unlawfully
5. a law requires erasure
6. it was collected when you were a child, for an online service

Not if the data is needed for free speech, a legal duty or public task, public health, research/archiving, or legal claims.

📌 **Data Protection Officer (DPO)** ⭐
- **Required when:** the organisation is a public authority, **or** its core work is large-scale regular monitoring of people, **or** large-scale processing of special-category/criminal data.
- **Tasks:** advise the organisation and staff · monitor compliance (policies, training, audits) · advise on DPIAs (data protection impact assessments) · cooperate with the supervisory authority · be the contact point for the authority and for data subjects.
- Independent: reports to top management; can't be penalised for doing the job.

📌 **Numbers:** report a breach to the authority within **72 hours** · child's consent age **16** (countries may lower it to 13) · fines up to **€20 m or 4%** of worldwide turnover, whichever is higher.

## 1.6 DPDP Act 2023 (India) ⭐⭐

> 🧠 India's GDPR-lite: consent first, 4 rights, huge fines, one Board. The guidelines list the **whole Act**.

📌 **Basics:** Act No. 22 of 2023 (assent **11 Aug 2023**). Covers **digital** personal data processed in India (and paper data later digitised), plus processing abroad that offers goods/services to people in India. **Not covered:** personal/domestic use, and data the person made public.
- **Status:** DPDP Rules notified **Nov 2025**, phased in: the Board from Nov 2025, consent managers from Nov 2026, most duties from **May 2027**.

📌 **Words** (⚠️ use the Indian terms in DPDP answers)

| DPDP | GDPR twin | Meaning |
|---|---|---|
| Data Principal | data subject | the person (for a child, includes the parent) |
| Data Fiduciary | controller | decides why and how |
| Data Processor | processor | processes for the fiduciary under a contract |
| Consent Manager | — | Board-registered platform to give, manage and withdraw consent in one place |
| Significant Data Fiduciary (SDF) | — | a large or high-risk fiduciary named by the government |
| Data Protection Board of India | supervisory authority | regulator and adjudicator (appeals go to TDSAT) |

📌 **Personal data breach** ⭐ (s.2(u)): any unauthorised processing, or accidental disclosure, acquisition, sharing, use, alteration, destruction or loss of access to personal data, that compromises its **confidentiality, integrity or availability**.

📌 **When processing is allowed:** for a lawful purpose, **and** with either
- **consent:** free, specific, informed, unconditional, unambiguous, by a clear "yes" action, limited to what's needed. A **notice** comes first (what data, why, how to complain). Withdrawing must be **as easy as** giving it; **or**
- **legitimate uses** (s.7, no consent needed): data you gave voluntarily for a purpose · State benefits/licences · State functions · legal duty or court order · medical emergency · epidemic · disaster · employment.

📌 **Duties of a Data Fiduciary** (s.8) ⭐ (7: "prevent and report breaches")
1. Responsible even if a processor does the work
2. Use processors only under a valid contract
3. Keep data complete, accurate and consistent (if used for decisions or shared)
4. Technical and organisational measures
5. **Reasonable security safeguards to prevent breaches** ← prevent
6. **On a breach, inform the Board and every affected Data Principal** ← report (the 2025 Rules add a detailed report to the Board within 72 hours)
7. Erase data when consent is withdrawn or the purpose is over (unless a law says keep it)
8. Publish a contact person (the DPO, for an SDF)
9. Run a grievance redressal system

📌 **Children** (s.9): a child is under **18** · verifiable parental consent · no tracking, behavioural monitoring or targeted ads · nothing harmful to the child's well-being.

📌 **SDF extra duties** (s.10): a DPO based in India · an independent data auditor · periodic DPIAs and audits.

📌 **Rights of the Data Principal** (s.11–14). Only **4**. Mnemonic **ACGN**: "**A** **C**at **G**ets **N**ine lives" (nominate = for after death)
1. **A**ccess: a summary of your data and who it's shared with
2. **C**orrection and erasure
3. **G**rievance redressal (use this before going to the Board)
4. **N**ominate someone to act for you after death or incapacity

📌 **Duties of the Data Principal** (s.15) ⭐ (3). India also puts duties on the citizen:
1. Follow the law while using these rights
2. Don't impersonate anyone
3. Don't hide important information when giving data for a government ID or document
4. Don't file false or frivolous complaints
5. Give only true information when asking for a correction or erasure

Penalty: up to **₹10,000**.

📌 **Penalties (Schedule):** no security safeguards **₹250 cr** · breach not reported **₹200 cr** · children's rules **₹200 cr** · SDF duties **₹150 cr** · anything else **₹50 cr**. Fines go to the government; victims get **no compensation**.

📌 **Also:** data can go abroad except to countries the government blacklists (a **negative list**). Exemptions (s.17) include crime prevention and investigation, courts, legal claims, research and statistics, and State security.

📌 **GDPR vs DPDP** (draw this)

| | GDPR | DPDP 2023 |
|---|---|---|
| The person | data subject | Data Principal |
| Legal grounds | 6 lawful bases | consent + legitimate uses |
| Rights | 8 (incl. portability, objection) | 4 (no portability, no objection) |
| Child | under 16 | under 18 |
| Breach report | authority within 72 h | Board + every affected person |
| Max fine | €20 m / 4% of turnover | ₹250 crore |
| Covers | all personal data | digital personal data |
| Special categories | yes | no |

---

# 🟧 UNIT 2 · Attacks, breaches, cryptography (12 h)

## 2.1 Security goals: CIA + authenticity + accountability ⭐⭐

> 🧠 Three things to protect (**C**, **I**, **A**), plus two that prove *who*: **authenticity** (is it really them?) and **accountability** (who did it?).

⭐ Asked in **both** 2025 papers (7 marks), plus "objectives of cybersecurity with a diagram" (8).

📌 **Cybersecurity** (ITU-T X.1205, roughly): the tools, policies, safeguards, training and technologies used to protect an organisation's and its users' assets in the cyber environment.

| Goal | Plain meaning | Hospital example | Broken by |
|---|---|---|---|
| **Confidentiality** | only authorised people can see the data (covers privacy too) | only Riya's doctor reads the report | eavesdropping, leaks |
| **Integrity** | no improper changes to data or the system | nobody secretly edits a blood group | modification |
| **Availability** | timely, reliable access for authorised users | records open during an emergency | DoS, ransomware |
| **Authenticity** | genuine and verifiable: users are who they claim; data comes from a trusted source | the lab report really came from the lab | masquerade, spoofing |
| **Accountability** | every action can be traced to one entity | the log shows which nurse opened the file | shared logins, no logs |

📌 **How authenticity and accountability complement CIA** (the second half of the question)
- CIA protects the **data**. Authenticity protects trust in the **source**: a message can be secret and unaltered and still come from an impostor.
- No system is perfectly secure, so you must be able to **trace** what happened. Accountability (logs, audit trails) supports **non-repudiation, deterrence, fault isolation, intrusion detection, recovery and legal action**.

📌 **Diagram**

```text
                 Confidentiality
                       /\
                      /  \
                     /DATA\
                    /  &   \
                   /SERVICES\
                  /__________\
          Integrity          Availability

    + Authenticity (is it genuine?)    + Accountability (who did it?)
```

## 2.2 Threats and attacks ⭐⭐

> 🧠 A **threat** is a danger that *could* happen. An **attack** is someone actually doing it.

📌 **Threat vs attack** ⭐
- **Threat:** a possible danger, a circumstance or capability that *could* exploit a weakness.
- **Attack:** an actual, deliberate attempt to break security.
- Example: "the door lock is weak and burglars exist" is a threat. "Someone is picking the lock" is an attack.

📌 **Passive attacks: watch, don't touch.** Mnemonic: passive people just **R**e**T**weet.
1. **R**elease of message contents: reading the email, file or call.
2. **T**raffic analysis: the data is encrypted, so study the pattern instead: who talks to whom, how often, how much.

→ Nothing changes, so they're hard to **detect**. Focus on **prevention** (encryption).

📌 **Active attacks: change, fake or block.** Mnemonic: **Mr MD** is active.
1. **M**asquerade: pretend to be someone else (e.g. reuse a captured login to get their privileges).
2. **R**eplay: capture a valid message and send it again later (e.g. resend "pay ₹5,000").
3. **M**odification: alter, delay or reorder a message ("give Ram access" → "give Shyam access").
4. **D**enial of service: block or flood a service so real users can't use it.

→ Hard to **prevent** completely. Focus on **detect and recover**.

| | Passive | Active |
|---|---|---|
| Changes data? | no | yes |
| Types | release of contents, traffic analysis | masquerade, replay, modification, DoS |
| Detection | very hard | easier |
| Defence | prevent (encryption) | detect + recover |
| Goal hit | confidentiality | integrity, authenticity, availability |

⭐ **2025:** "What is a masquerade / replay attack? Active or passive? Justify" (3 each)
- **Masquerade → active.** The attacker inserts a false identity into the system and gets privileges they shouldn't have. Passive attacks only observe.
- **Replay → active.** Re-sending a captured message causes an unauthorised effect, such as a double payment.

## 2.3 Security services and mechanisms ⭐

> 🧠 A **service** is *what* protection you get. A **mechanism** is *how* it's done.

📌 **Security service** (X.800): a service a system provides to keep the system, or data in transit, secure.

| Service | Promise | Mechanism behind it |
|---|---|---|
| Authentication | the other side is who it claims (peer entity); the data came from who it claims (data origin) | passwords, authentication exchange, certificates |
| Access control | only allowed users can use a resource | permissions, ACLs |
| Data confidentiality | no unauthorised disclosure | encryption |
| Data integrity | data arrives exactly as sent (nothing changed, added, deleted or replayed) | hash, MAC |
| Non-repudiation | sender or receiver can't deny it later | digital signature |
| Availability | usable on demand | backups, redundancy, DoS protection |

📌 **Mechanisms** (X.800): encipherment (encryption) · digital signature · access control · data integrity · authentication exchange · traffic padding · routing control · notarization (a trusted third party).

⭐ **2025:** "What is a security service? Explain any two" (3) → the definition + any two rows of the table.

## 2.4 Data breaches and their impact ⭐

> 🧠 An **attack** is the attempt. A **breach** is when data actually gets out or is lost, through an attack **or** an accident.

- **Definition** (GDPR): a security failure leading to accidental or unlawful destruction, loss, alteration, unauthorised disclosure of, or access to, personal data. (DPDP's version is in 1.6.)
- **Causes:** hacking · phishing/social engineering · weak or reused passwords · insiders · malware/ransomware · human error (wrong email, open cloud storage, lost laptop) · unpatched software.
- **Impact on people:** identity theft, financial fraud, discrimination, harassment, distress, loss of control.
- **Impact on the organisation:** fines (GDPR €20 m / 4%; DPDP ₹250 cr), lawsuits, lost customers and trust, falling share price, recovery costs, downtime.
- **Examples:** Equifax 2017 (unpatched software, ~147 million people) · Cambridge Analytica 2018 (data gathered through a quiz app was used for political profiling: misuse of *authorised* access).
- **After a breach:** GDPR → tell the regulator within 72 h (and the people affected, if the risk is high). DPDP → tell the Board and every affected person.

## 2.5 Cryptography basics

> 🧠 Turn readable data into gibberish that only the right key can undo, and detect any tampering.

- **Definition** (NIST): the discipline of transforming data to hide its meaning, prevent its unauthorised use, or prevent undetected modification.
- **Words:** **plaintext** (readable) → *encryption* → **ciphertext** (scrambled) → *decryption* → plaintext. **Key** = the secret that controls it. **Cryptanalysis** = attacking the maths. **Brute force** = trying every key.
- **Rule** (Kerckhoffs): the algorithm can be public; only the **key** must stay secret.

| Family | Keys | Examples | Used for |
|---|---|---|---|
| Keyless | 0 | hash functions, random number generators | integrity, fingerprints |
| Single-key (symmetric) | 1 shared | AES, DES; MACs | bulk encryption |
| Two-key (asymmetric) | public + private | RSA, ECC, DSA | key exchange, signatures, login |

## 2.6 Symmetric encryption ⭐

> 🧠 One lock, one key, and both people have a copy.

- **5 ingredients:** plaintext · encryption algorithm · secret key · ciphertext · decryption algorithm.
- **2 requirements:** a strong algorithm; a secret key that is shared safely.
- **Attacks:** cryptanalysis (exploit the algorithm) and brute force (try every key; on average half of them). Defence: a strong algorithm and a long key.
- **AES** is the standard (128/192/256-bit keys). **DES** (56-bit) is dead.
- A block cipher encrypts fixed chunks (AES); a stream cipher encrypts bit by bit.
- ⚠️ Weakness: **key distribution**. n people need n(n−1)/2 keys (100 people → 4,950 keys).

## 2.7 Asymmetric (public-key) encryption ⭐

> 🧠 A public padlock anyone can snap shut, and a private key only you have.

- **6 ingredients:** plaintext · encryption algorithm · **public key** · **private key** · ciphertext · decryption algorithm.
- Getting the public key from the private one is easy. Getting the private key from the public one is practically impossible.
- **The two directions** (exam favourite):
  - Encrypt with the **receiver's public key** → only the receiver can read it → **confidentiality**.
  - Encrypt (sign) with **your own private key** → anyone can check it with your public key → **authentication** (proof it was you).
- **Uses:** encryption · digital signatures · key exchange · user authentication.
- It's **slow**, so it only handles small things (a key, a hash). The real world uses **hybrid** encryption: RSA or Diffie–Hellman shares a session key, then AES encrypts the data. That's how HTTPS works.
- RSA (2048-bit) · ECC (same strength, smaller keys) · Diffie–Hellman (key exchange only).

📌 **Symmetric vs asymmetric** ⭐ (3)

| | Symmetric | Asymmetric |
|---|---|---|
| Keys | 1 shared secret | public + private pair |
| Speed | fast | slow |
| Key distribution | hard | easy (publish the public key) |
| Keys for n users | n(n−1)/2 | 2n |
| Non-repudiation | no (both sides have the key) | yes (only you hold your private key) |
| Use | bulk data | key exchange, signatures |
| Examples | AES, DES | RSA, ECC |

## 2.8 Hash functions ⭐⭐

> 🧠 A fingerprint of data. Same input → same hash. Change one bit → a totally different hash. You can't go backwards.

📌 **Hash function H:** takes input of any length and gives a fixed-length output (the hash value or digest). SHA-256 → 256 bits = 64 hex characters.

📌 **Requirements** (7)

| Property | Meaning |
|---|---|
| Variable input size | works on any length |
| Fixed output size | always the same length |
| Efficiency | fast to compute |
| **Preimage resistant** (one-way) | given a hash h, you can't find any x with H(x) = h |
| Second preimage resistant (weak collision resistant) | given x, you can't find another y with H(y) = H(x) |
| Collision resistant (strong) | you can't find *any* pair x ≠ y with H(x) = H(y) |
| **Pseudorandomness** | the output looks random and passes randomness tests |

⭐ **2025** (3): **preimage resistant** = one-way: from the fingerprint you can't rebuild the data. **Pseudorandomness** = the output looks like random noise with no visible link to the input, so a tiny change to the input flips about half the output bits.

📌 **Uses** ⭐ (8: "purpose of a hash in digital signatures and message integrity")
1. **Message integrity:** send the message + its hash, protected with a secret key (a **MAC**). The receiver recomputes the hash and compares. A match means it wasn't altered and came from someone with the key.
2. **Digital signatures:** sign the **hash**, not the whole message. It's faster (the hash is short), and any change to the message changes the hash, so the signature fails.
3. **Passwords:** store **salt + hash**, never the password. A salt is a random value per user, so identical passwords look different and precomputed (rainbow) tables fail. Use slow hashes: bcrypt, scrypt, Argon2.

Algorithms: SHA-2 (224/256/384/512) and SHA-3 are safe. MD5 and SHA-1 are broken.

| | Hashing | Encryption |
|---|---|---|
| Reversible? | no (one-way) | yes, with the key |
| Key? | no | yes |
| Output | fixed size | about the input size |
| For | integrity, passwords | confidentiality |

⚠️ Hashing ≠ anonymization: the same input always gives the same hash, so records stay linkable, and short inputs (phone numbers) can be brute-forced.

## 2.9 Digital signatures ⭐⭐

> 🧠 A cryptographic stamp. It proves **who** sent something and that **nothing changed**.

📌 **Definition** (FIPS 186-4): the result of a cryptographic transformation of data that provides origin authentication, data integrity and signatory non-repudiation.

📌 **Create and verify** ⭐ (7)

```text
SENDER (Bob)                               RECEIVER
message ─► hash ─► encrypt with            message ───► hash ──────────────► h1
                   Bob's PRIVATE key       signature ─► decrypt with
                   = signature                          Bob's PUBLIC key ──► h2
send: message + signature ───────────────► h1 == h2 ?  ✅ genuine and unchanged
                                                        ❌ forged or altered
```

- Gives: origin authentication · integrity · non-repudiation.
- ⚠️ **No** confidentiality: anyone can read the message. Encrypt it separately for secrecy.

⭐ **2025:** "Can digital signatures be forged? If not, why?" (3) → **No, not in practice:**
1. Signing needs the signer's **private key**, which can't be worked out from the public key.
2. Change one bit of the message and the hash changes, so the old signature fails.
3. Collision resistance means you can't find a different message with the same hash.

Forgery is only possible if the private key is stolen or a weak algorithm (MD5) is used. That's why certificates can be revoked.

📌 **Digital vs electronic signature:** a digital signature is cryptographic and verifiable; an electronic signature is any electronic mark (typed name, scanned signature). Every digital signature is electronic; not every electronic signature is digital.

## 2.10 Certificates and PKI ⭐

> 🧠 How do you know a public key really belongs to "Bob"? A trusted authority vouches for it.

- **Problem:** anyone can publish a key and claim to be Bob (a man-in-the-middle).
- **Public-key certificate:** Bob's identity + Bob's public key + validity dates + CA details, **signed by a Certification Authority (CA)**. Standard format: **X.509**.
- **PKI parts:** **CA** (issues, signs and revokes certificates) · **RA** (registration authority: checks identity for the CA) · **repository** (stores certificates and revocation lists) · **CRL** (the list of revoked certificates) · **end entity** (the owner) · **relying party** (whoever trusts the certificate).

⭐ **2025:** "Importance of public-key certificates and CAs" (3) →
- They bind a public key to a real identity, which stops impersonation and man-in-the-middle attacks.
- Anyone can verify a key without contacting its owner (it scales).
- They make HTTPS, signed software and e-signatures trustworthy. Browsers ship with trusted root CA certificates.
- A stolen key can be revoked.

📌 *(extra)* **Practical choices:** use standard algorithms and key lengths: AES-128+ · SHA-2/SHA-3 · RSA or DSA 2048+ · ECDSA 224+. Crypto modules are certified under FIPS 140-2 (4 security levels). Lightweight crypto suits IoT devices; post-quantum crypto exists because quantum computers would break RSA and ECC.

---

# 🟩 UNIT 3 · Data collection, use & reuse + anonymization (8 h)

## 3.1 Harms from collecting, using and reusing data ⭐⭐

> 🧠 Harm doesn't only come from **stolen** data (insecure use). It also comes from **legal** data processed **badly** (imprecise use), and the law mostly ignores the second kind.

📌 **What people fear** (public surveys, Taylor §II.A)
- **loss of control** over their data, leading to privacy invasion or **identity theft and fraud**
- **nuisance marketing** and badly targeted ads
- **discrimination** by the government or insurers
- In one survey, **loss or theft of data** was the number one concern.
- People still share data (the **privacy paradox**), because nobody tells them what the deal really costs.

📌 **Insecure vs imprecise use** ⭐ (3)

| | Insecure use | Imprecise use |
|---|---|---|
| What | unauthorised or illegal use | authorised use done badly (inaccurate algorithms) |
| Examples | theft, leaks, sharing without permission | wrong credit score, bad health app, poor recommendations |
| Harms | fraud, identity theft, discrimination | **the same harms** |
| Does the law cover it? | **yes**: data-protection law was built for this | **mostly no**: the law checks the purpose, not accuracy |

- **Evidence:** 3 of 4 melanoma-checking apps called 30% or more of real melanomas "not concerning" · fitness wearables made weight-loss programmes *less* effective · filter bubbles · differential pricing (your data marks you as someone who'll pay more).
- To judge whether processing helps or harms, you need **outcome data**: false-positive and false-negative rates and the cost of each error, not just the stated purpose.

📌 **Consumer protection vs data protection** ⭐ (asked alongside the harms question, 7; Taylor §III.C)
- **The split:** data-protection law handles **insecure** use (unauthorised, illegal). Whether a *legal, consented* use is actually good or harmful is left to **consumer-protection** bodies, like any faulty product.
- **Why the split seems needed:** data-protection law checks purpose, consent and security. It never asks whether the product **works**, and imprecise use looks like a product-quality problem.
- ⚠️ **The author argues against the split**, for practical reasons:
  1. It doesn't match how the public sees it: both feel like privacy harms.
  2. Splitting the two kinds of risk is confusing and cumbersome.
  3. The expertise doesn't divide neatly between consumer and privacy issues.
- So privacy regulators should also demand outcome data (error rates). Testing from outside is costly and less reliable.

📌 **Harms of collection and reuse**
- **Collection:** chilling effect (people self-censor when watched) · power imbalance · every stored record is a future breach.
- **Reuse:** function creep (collected for A, used for B) · aggregation (harmless pieces combine into a sensitive picture) · re-identification (Sweeney joined "anonymous" hospital records with voter lists on ZIP + DOB + gender and found the governor's own record).

⭐ **2025:** "Potential harms caused by loss of privacy" / "Problems users face with the use of their personal data, with an example" (7 each) →
- identity theft and fraud · discrimination (insurance, loans, jobs) · nuisance marketing and manipulation · loss of control and autonomy · reputational damage · wrong decisions about you (imprecise use) · paying more (differential pricing)
- **Example:** a fitness app shares heart-rate data with an insurer and the premium goes up; or a skin-cancer app says "looks fine" when it isn't.

## 3.2 Introduction to anonymization ⭐⭐

> 🧠 Keep the facts, cut the link to the person.

📌 **Anonymization** (book): a set of techniques that modify the original data so it no longer resembles the original value, but keeps its **semantics and syntax**. In plain words: nobody can link a person to their sensitive data, and the data stays useful.

📌 **Venkataramanan's recipe**
- **EI** → remove or mask completely
- **QI** → transform (generalize, perturb) so they no longer single anyone out
- **SD** → keep as it is; that's what analysts need

| Term | Can it be reversed? |
|---|---|
| De-identification | maybe (a code or key may still exist) |
| Pseudonymization | yes, with the key; records stay linkable |
| Anonymization | no: there's no key, and it can't reasonably be linked back |

📌 **Why anonymize** ⭐ (3: "need for anonymizing data"). Companies must share data, and the book's use cases show where:
1. **Data mining and analysis:** researchers and analysts *(data at rest)*
2. **Application testing:** realistic test data without real customers *(at rest)*
3. **Business operations:** outsourced/BPO staff work on live data *(in motion)*
4. **Application support:** support teams see production data *(in motion)*
5. **Auditing and reporting** for regulatory compliance *(in motion)*

Plus: the law pushes for it (truly anonymous data falls outside GDPR), and released data can be joined with public data to re-identify people.

📌 **Privacy vs utility: why a perfect balance is impossible** ⭐ (3)
- Usefulness lives in the **links between QI and SD** (e.g. age ↔ disease). Protecting privacy means distorting the QIs, which weakens exactly those links.
- More privacy means less utility, and the reverse. Encryption is all-or-nothing (fully private, useless for analysis); anonymization is shades of grey, so you have to pick a point.
- You can't know what an attacker already knows (**background knowledge**), so no amount of distortion makes the risk zero.
- Each use needs different fields. HIPAA removes admission dates, which kills studies of treatment timing.
- There's **no single measure** of privacy vs utility. Privacy is relative: measured statistically (variance) or by what an attacker could infer. Utility = how close the anonymized data's distribution stays to the original (for test data: test coverage).

## 3.3 Methods of protecting data ⭐ (8)

> 🧠 The book gives three: **lock it** (cryptography), **blur it** (anonymization), **swap it** (tokenization).

| Method | What it does | Example | Catch |
|---|---|---|---|
| **Cryptography** | the oldest technique: encrypt so only key holders can read | an encrypted patient database; advanced forms: secure multiparty computation, zero-knowledge proofs | encrypted data can't be read or analysed, and **a leaked key means total loss of privacy** |
| **Anonymization** | modify values so they don't resemble the original but keep their meaning and format | age 23 → 20–30 | balancing privacy and utility is hard |
| **Tokenization** | replace sensitive data with non-sensitive placeholders (**tokens**) in the same format, with no link to the original | the card industry: `4111…1111` → `9274…5531` | the real values must be kept safe elsewhere; tokens are useless for analysis |

*(Hashing gets only a passing mention: a one-way fingerprint, but the same input always gives the same hash, so it stays linkable.)*

## 3.4 Anonymization techniques ⭐

> 🧠 Hide it, blur it, or jiggle it.

| Technique | What it does | Example |
|---|---|---|
| Masking / suppression | hide or delete a value (or a whole row) | `9876543210` → `XXXXXX3210` |
| Generalization | make it less precise | age 23 → 20–30 · pincode 110021 → 1100\*\* |
| Perturbation (noise) | add small random changes | salary ± 2% |
| Swapping | exchange values between records | swap two people's pincodes |
| Tokenization / pseudonyms | replace with a token; the mapping is kept separately | Riya Sharma → `P-1042` |

📌 **Group-based models** (each one fixes the one before)
- **k-anonymity:** every record matches at least **k − 1** others on its QIs, so each person hides in a crowd of k.
  ⚠️ If everyone in a crowd has the same disease, you still learn it (**homogeneity**). It hides *who*, not *what*.
- **l-diversity:** each crowd must contain at least **l different** SD values.
  ⚠️ It still leaks if the values are similar or skewed.
- **t-closeness:** each crowd's SD distribution must be within **t** of the whole table's.
  ⚠️ Push it hard and utility collapses.

📌 **Differential privacy (DP):** add measured noise to query **answers**, so the result barely changes whether or not *you* are in the data.
- **ε (epsilon)** = privacy loss. Smaller ε → more noise → more privacy, less accuracy.
- Noise size ∝ **sensitivity ÷ ε** (sensitivity = the most one person can change the answer; for a count it's 1).
- ε adds up over queries, so you set a **privacy budget**.
- Today's gold standard (the US Census uses it). ⚠️ It protects individuals, not groups, and the noise can wipe out small groups.

📌 **Anonymization design principles** (§1.6, short version): each principle is *scientific* or *normative*, written as **Name → Rationale → Implications**. Examples from the book:
- classify every attribute into EI, QI, SD and NSD, with clear boundaries
- understand what the data means **in this application** before picking a technique
- mask data consistently across all applications in a domain

## 3.5 Challenges in anonymizing data ⭐⭐

> 🧠 The more columns, links and timestamps the data has, the harder it is to hide people.

📌 **General challenges**
- **Background knowledge:** the attacker may already know things, which blurs the line between QI and SD
- **High dimensionality:** with many columns, almost everyone is unique
- **Utility loss:** stronger protection breaks the patterns analysts need
- **Re-identification risk is never zero**

📌 **By type of data** (Venkataramanan §1.7)

| Data type | What it looks like | Main challenges |
|---|---|---|
| **Multidimensional** (tables) | one row per person, columns = attributes | QI/SD boundary unclear (background knowledge) · high dimensionality · clusters in SD · privacy–utility balance |
| **Transaction** | shopping baskets: a sparse 0/1 table with thousands of columns | high dimensionality + sparsity · fixed-schema table methods don't apply |
| **Longitudinal** | repeated records of the same person over time (patient visits) | must keep clusters, correlation within a cluster, and time order · still prevent identity and attribute disclosure |
| **Graph** | people = nodes, relationships = edges (social networks) | identity, link and content disclosure · graph metrics (centrality, betweenness, closeness, path length) can identify nodes · one change ripples through the whole network |
| **Time series** | long sequences of readings (ECG, smart meter) | high dimensionality · keep statistics like mean and variance · still support range and pattern queries · stop identity and linkage attacks |

⭐ **2025:** "How is anonymization done in multidimensional data? What are the challenges?" (7) → **EI** masked/removed · **QI** generalized or perturbed (e.g. k-anonymity) · **SD** kept as is · then the challenges in the first row.

⭐ **2025:** "Challenges in privacy preservation of time series data" (3) → the last row.

---

# 🟪 UNIT 4 · Ethics: surveillance, ethics, bias (5 h)

## 4.1 Privacy and surveillance ⭐⭐

> 🧠 Modern surveillance doesn't just watch. It **sorts people and acts on predictions**, so judge it by its **error rates**.

📌 **Model surveillance system: 5 steps** ⭐ (both papers, 7–8 marks, "with a neat diagram")
1. **Define:** pick what to predict (e.g. "likely to default", "likely to respond to a drug") and the attributes linked to it.
2. **Identify:** collect those attributes and sort people into segments.
3. **Intervene:** treat each segment differently (ads, loan offers, wiretaps, prescriptions).
4. **Observe outcomes:** record what actually happened.
5. **Test the error rate:** compare predictions with outcomes. Count false positives and false negatives and the cost of each. Is the net effect good?

```text
  ┌──► 1. DEFINE ──► 2. IDENTIFY ──► 3. INTERVENE ──┐
  │    what to         collect data,    act on each   │
  │    predict         sort people      segment       │
  │                                                   ▼
  └──── 5. TEST ERROR RATE ◄──── 4. OBSERVE OUTCOMES ─┘
        false +/− and costs        what really happened
```

- The book groups them: steps 2–3 = **intervention**, steps 4–5 = **monitoring**.
- **Net benefit** = the gain from correct predictions − the cost of false positives and false negatives. If it's negative, the system does **net harm**.
- **Why steps 4–5 matter:** older surveillance stopped at step 3. Without outcome data you can't tell whether it helps.
- **Example:** breast-cancer screening was assumed to help. A Cochrane review (2013) suggested it may do more harm than good, because false positives lead to unnecessary treatment. You'd never see that from the *purpose* alone.
- **Why it drifts toward harm:** systems optimise for clicks or profit, not your welfare · filter bubbles · the operator's best trade-off isn't yours.

## 4.2 Ethics of data collection and use ⭐

> 🧠 **Legal ≠ ethical.** The law asks "was the purpose lawful, and was there consent?" Ethics asks "is this actually good for people?"

📌 **Why consent fails:** too complex to read · take-it-or-leave-it power imbalance · asks for far more than needed · you can't see what will be inferred · always-on devices give no moment to ask · notices give false comfort.

📌 **Transparency's limit:** knowing *what* an algorithm is for doesn't tell you *whether it works*. GDPR gives no real "right to explanation" (Wachter et al.), only a generic description of consequences.

📌 **The book's fix** (Taylor §III): from medical ethics, **consent and oversight are complementary, not alternatives**. Both need **outcome data**: false-positive and false-negative rates and their costs. Without it, a privacy notice only gives **false assurance**.

⭐ **2025:** "Ethical principles organisations should follow when collecting user data" (3) →
1. Collect only what's needed, for a clear purpose
2. Be transparent; get real, informed consent; make withdrawal easy
3. Don't reuse data for purposes people wouldn't expect
4. Keep it secure; delete it when the purpose ends
5. Be fair: test for bias, publish accuracy, let a human review big decisions
6. Be accountable: treat the law as the minimum

⭐ **2025:** "Differentiate between law and ethics in cybersecurity" (3)

| | Law | Ethics |
|---|---|---|
| What | rules made and enforced by the State | moral principles of right and wrong |
| Binding? | yes, with penalties | voluntary (professional codes, conscience) |
| Level | the minimum | above the minimum |
| Example | DPDP fine for not reporting a breach | reporting a bug you found instead of exploiting it |

Something can be legal and still unethical (sneaky consent screens, over-collecting data).

## 4.3 Bias and discrimination in data analysis ⭐

> 🧠 **Bias** is the flaw in the data or model. **Discrimination** is the unfair result for people.

📌 **Where bias comes from**

| Source | Example |
|---|---|
| Historical | hiring data mirrors years of male-only hiring |
| Representation | too few low-income patients in the training data |
| Measurement / proxy | arrests used as a proxy for crime; pincode standing in for caste or race |
| Deployment | a risk model built to offer support is used to punish |
| Feedback loop | more policing in an area → more arrests → "more crime" predicted there |

- **The law's blind spot:** a model that's worse for one ethnic group may be illegal discrimination. A model that's bad for **everyone** is usually legal. The law catches unequal treatment, not inaccuracy.
- **Privacy tools can add bias:** DP noise can erase small minority groups, and generalization can skew distributions.
- **GDPR on profiling:** a decision with legal or similarly big effects, made **only** by an algorithm, needs a contract, a law, or explicit consent.

⭐ **2025:** healthcare ML case. The data was skewed toward wealthy, majority-group patients, so predictions were worse for minority and low-income patients (8) →
1. **Was it ethical?** No. The data wasn't representative, so the model serves some patients worse than others. Even with valid consent, the *use* is unfair.
2. **How does bias become discrimination?** The model learns mostly from the majority. With few examples of minority patients, its errors are higher for them → missed or wrong risk scores → worse care for groups that are already disadvantaged.
3. **Fixes:** collect representative data (or re-weight/oversample) · measure accuracy **per group**, not just overall · remove proxy features like pincode · use fairness metrics (equal error rates) · keep a human in the loop for high-impact decisions · document the dataset · keep monitoring after deployment.

---

# 🧪 Practicals (the guidelines' list)

| # | Task | Core idea | Viva one-liner |
|---|---|---|---|
| 1 | Caesar cipher (substitution) | shift each letter by k: C = (P + k) mod 26 | weak: only 25 keys to brute-force; frequency analysis also breaks it |
| 2 | Rail Fence cipher (transposition) | write the text zig-zag over n rails, read row by row | letters are **moved**, not changed, so letter frequencies stay the same |
| 3 | SHA-256 of a password | `hashlib.sha256(p.encode()).hexdigest()` | 256 bits = 64 hex characters; one-way; add a salt |
| 4 | Leaked-password check (Have I Been Pwned) | send only the **first 5 characters** of the SHA-1 hash; compare the rest locally | the server never sees your password or its full hash (k-anonymity) |
| 5 | Password from dictionary words | pick 4 random words with `secrets` | `secrets` is cryptographically secure; `random` is predictable |
| 6 | Brute-force simulation | try every combination with `itertools.product` | keyspace = charset^length, so **length** beats complexity |
| 7 | Digitally signed document | sign with the private key, verify with the public key | change 1 byte and verification fails |
| 8 | Privacy audit of an organisation | data inventory → data-flow map → classify → check lawful basis/consent → find gaps → fix plan | first step: find all the data |
| 9 | Compliance plan (DPDP/GDPR) | list duties → assign owners → find gaps → controls → monitor and train | prove compliance with documents |
| 10 | Ethics case study | facts → stakeholders → harms/benefits → law → options → recommendation | say which framework you used and why |

Quick maths for P6: lowercase letters, length 6 → 26⁶ ≈ 309 million tries (~0.3 s at 10⁹ tries a second). Length 12 → 26¹² ≈ 9.5 × 10¹⁶ (~3 years).

<details>
<summary><b>Code for P1–P7 (click to open; all tested)</b></summary>

```python
# P1 Caesar cipher
def caesar(text, k, decrypt=False):
    if decrypt:
        k = -k
    out = ""
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            out += chr((ord(ch) - base + k) % 26 + base)
        else:
            out += ch
    return out

print(caesar("HELLO", 3))                # KHOOR
print(caesar("KHOOR", 3, decrypt=True))  # HELLO
```

```python
# P2 Rail Fence cipher
def zigzag(n, rails):        # row of each letter: 0,1,2,1,0,1,2,... when rails = 3
    cycle = 2 * (rails - 1)
    return [min(i % cycle, cycle - i % cycle) for i in range(n)]

def rail_encrypt(text, rails):
    if rails == 1:
        return text
    rows = zigzag(len(text), rails)
    return "".join(ch for r in range(rails) for ch, row in zip(text, rows) if row == r)

def rail_decrypt(cipher, rails):
    if rails == 1:
        return cipher
    rows = zigzag(len(cipher), rails)
    order = sorted(range(len(cipher)), key=lambda i: (rows[i], i))
    plain = [""] * len(cipher)
    for ch, pos in zip(cipher, order):
        plain[pos] = ch
    return "".join(plain)

c = rail_encrypt("WEAREDISCOVEREDFLEEATONCE", 3)
print(c)                     # WECRLTEERDSOEEFEAOCAIVDEN
print(rail_decrypt(c, 3))    # WEAREDISCOVEREDFLEEATONCE
```

```python
# P3 SHA-256 of a password
import hashlib

def sha256_hex(password):
    return hashlib.sha256(password.encode()).hexdigest()

print(sha256_hex("hello"))   # 2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824
```

```python
# P4 Check leaked passwords. users.txt has one "username,password" per line
import hashlib
import requests

def times_pwned(password):
    sha1 = hashlib.sha1(password.encode()).hexdigest().upper()
    prefix, suffix = sha1[:5], sha1[5:]          # only the prefix leaves your computer
    resp = requests.get(f"https://api.pwnedpasswords.com/range/{prefix}", timeout=10)
    for line in resp.text.splitlines():
        h, count = line.split(":")
        if h == suffix:
            return int(count)
    return 0

with open("users.txt") as f:
    for line in f:
        if not line.strip():
            continue
        user, pw = line.strip().split(",", 1)
        n = times_pwned(pw)
        print(user, f"LEAKED {n} times" if n else "safe")
```

```python
# P5 Password from random dictionary words
import secrets

words = open("words.txt").read().split()
password = "-".join(secrets.choice(words) for _ in range(4))
print(password)              # e.g. orbit-ledger-cobalt-harbor
```

```python
# P6 Brute-force simulation
import itertools
import string

def brute_force(target, max_len=4, chars=string.ascii_lowercase):
    tries = 0
    for n in range(1, max_len + 1):
        for combo in itertools.product(chars, repeat=n):
            tries += 1
            if "".join(combo) == target:
                return "".join(combo), tries
    return None, tries

print(brute_force("dog"))    # ('dog', 3101)
```

```python
# P7 Digital signature (pip install cryptography)
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes
from cryptography.exceptions import InvalidSignature

private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
public_key = private_key.public_key()
doc = b"I agree to share my reports with Dr. Mehta."

signature = private_key.sign(doc, padding.PKCS1v15(), hashes.SHA256())       # sign with PRIVATE key

try:
    public_key.verify(signature, doc, padding.PKCS1v15(), hashes.SHA256())   # verify with PUBLIC key
    print("VALID")
except InvalidSignature:
    print("FORGED or TAMPERED")
```

</details>

---

# ⚡ Last-minute sheet

## Numbers

| Topic | Numbers |
|---|---|
| GDPR | 2016/679 · applies 25 May 2018 · 99 articles, 11 chapters, 173 recitals · 7 principles · 6 lawful bases · 8 rights · breach report 72 h · child 16 · fine €20 m or 4% |
| DPDP | Act 22 of 2023 (11 Aug 2023) · Rules Nov 2025 (most duties from May 2027) · child 18 · 4 rights · 5 duties · ₹250 / 200 / 200 / 150 / 50 crore · principal ₹10,000 |
| Crypto | AES 128/192/256 · DES 56 (dead) · RSA 2048 · ECDSA 224 · SHA-256 = 64 hex characters · symmetric keys for n people = n(n−1)/2 |
| Anonymization | ZIP + DOB + gender identify 83% of the US (book; Sweeney's paper: 87%) · k-anonymity → l-diversity → t-closeness · DP noise ∝ sensitivity ÷ ε |
| History | 1890 Warren & Brandeis · 1960 Prosser (4 torts) · 1973 FIPPs (5) · 1980 OECD (8) · 2017 Puttaswamy (9 judges) |
| Evidence | 3 of 4 melanoma apps missed ≥ 30% · Cochrane 2013 on screening |

## 10 traps

1. Privacy ≠ security. Security protects data; privacy also judges *allowed* uses.
2. Encryption, hashing and pseudonymization are **not** anonymization.
3. k-anonymity hides *who*, not *what*.
4. Consent is **one of six** GDPR bases.
5. A digital signature gives **no** confidentiality.
6. Masquerade and replay are **active** attacks.
7. Threat ≠ attack ≠ breach (possible danger / attempt / data actually exposed).
8. For secrecy, encrypt with the **receiver's public** key. For proof, sign with **your private** key.
9. DPDP: a child is under **18** (GDPR: 16), only 4 rights, no portability.
10. Sensitivity depends on **context**.

## 🎤 60-second answer: "Tell me about data privacy"

"Data privacy is a person's control over their personal data: what is collected, by whom, why, and who receives it. Security protects data; privacy also asks whether a use is acceptable at all. Laws such as GDPR and India's DPDP Act set the rules: a lawful purpose, consent, minimal collection and enforceable rights. Technology enforces them: encryption, hashing, digital signatures, anonymization and differential privacy. The hardest problem today isn't theft. It's authorised processing that is inaccurate or biased."
