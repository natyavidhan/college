# Data Privacy in 1 Hour ⏱️

DSE · Sem V · paper code 2343010010 · built on the DU guidelines and the two 2025 papers

> **Rules:** set a 60-minute timer and go top to bottom without opening anything else. Each topic shows its minutes; if you're over, skim and move on.
> ⭐ = asked in a 2025 paper (the answer is right there) · ⭐⭐ = asked in **both** papers.
> Need more for a long answer, or the practical code? → [Full notes](Data_Privacy_Full_Notes.md)

**The exam:** 3 h · 90 marks · Q1 = ten 3-mark one-liners (compulsory) · then any 4 of 5 questions (7 + 8 marks each).

- [ ] **0:00–0:16** 🟦 Unit 1 · privacy, PII, GDPR, DPDP
- [ ] **0:16–0:31** 🟧 Unit 2 · CIA, attacks, crypto, signatures
- [ ] **0:31–0:34** ☕ break
- [ ] **0:34–0:46** 🟩 Unit 3 · harms, anonymization
- [ ] **0:46–0:54** 🟪 Unit 4 · surveillance, ethics, bias
- [ ] **0:54–1:00** 🎯 self-test

---

## 🟦 0:00–0:16 · Unit 1: Privacy, PII, laws

### What privacy is · 2 min

- **Data privacy** = a person's right to control what personal data about them is collected, by whom, why, and who gets it. Privacy = **control**, not secrecy.
- **Privacy vs security** ⭐: security asks **how** to protect data; privacy asks **should** we use it, and for what. Security protects data; privacy protects people. An encrypted database reused for marketing is secure but not private.
- **Privacy vs anonymity** ⭐: privacy = we know **who**, not the fact. Anonymity = we know the **fact**, not who. Two sides of the same coin.
- **Privacy by Design** ⭐: build privacy in from day one, private **by default**, for the data's whole life. The 7 principles: **P**roactive · **D**efault · **E**mbedded · **F**ull functionality · **E**nd-to-end security · **V**isibility · **R**espect for users → "**P**lease **D**on't **E**ver **F**orget **E**very **V**isitor's **R**ights".

### Stakeholders ⭐⭐ · 2 min

Example: a hospital.

| Who | Role |
|---|---|
| Company | the hospital: holds the data, legally responsible |
| Customer / record owner | the patient whose PII it is |
| Government | makes the rules (DPDP Board) |
| Data anonymizer | anonymizes data before it's shared |
| Data analyst | mines anonymized data (pharma researcher) |
| Tester | tests apps on anonymized copies |
| Business operations employee | works on live data, sees it masked (call centre sees `XXXX-1234`) |
| Adversary | tries to steal or re-identify (hacker, nosy insider) |

### PII and sensitive data ⭐⭐ · 4 min

- **PII** = information that can **distinguish or trace** a person, or is **linked/linkable** to them. If it can point to you, alone or combined, it's PII.
- **Sensitive PII** = harmful if leaked: health, money, biometrics, Aadhaar, passport, criminal record. ⚠️ Context decides.
- **Jarmul's 3 types:** PII · person-related data (interests, location; can identify you by inference) · proprietary/confidential business data.

| Type | Means | Examples |
|---|---|---|
| **EI** explicit identifier | names you directly | name, Aadhaar, passport, voter ID |
| **QI** quasi-identifier | identifies when combined | DOB, gender, ZIP, **email, phone** (the book puts these in QI) |
| **SD** sensitive data | the secret fact | disease, salary, income |
| **NSD** non-sensitive data | harmless | everything else |

- ZIP + DOB + gender identify **83%** of the US (the book; Sweeney's paper says 87%). That's why QIs are dangerous.
- ⭐ **"Is it PII?"** DOB ✅ (QI) · device ID ✅ (unique) · public job title ❌ alone (✅ if unique, like "CEO of Infosys") · name + address ✅ · IP address ✅ (linkable) · social media account ✅ · truly anonymous survey ❌
- ⭐ **Two ways to anonymize QIs:** generalization (age 23 → 20–30) and perturbation (add small noise).

### History · 1 min

1890 Warren & Brandeis: privacy = "**the right to be let alone**" (triggered by cameras and gossip papers) → 1973 FIPPs / 1980 OECD's 8 principles → 2017 **Puttaswamy**: privacy is a fundamental right in India (Art 21) → 2018 GDPR → 2023 DPDP Act.

⭐ *Right to privacy in the digital age:* phones, apps and AI collect and predict all the time, and one breach hits millions, so privacy now means control over your data, enforced by GDPR and the DPDP Act.

### GDPR (EU) ⭐ · 3 min

- Regulation 2016/679, applies from **25 May 2018**, to anyone anywhere handling EU residents' data.
- ⭐ **Terms:** natural person = a human · legal person = an organisation (its own data isn't protected) · data subject = the person the data is about · controller = decides why and how · processor = works for the controller.
- ⭐ **Objectives:** protect people's right to data protection · let data flow freely within the EU · give people control · the same protection in every EU country.
- **7 principles** ("**L**azy **P**eople **D**on't **A**lways **S**tudy **I**n **A**dvance"): Lawfulness, fairness & transparency · Purpose limitation · Data minimisation · Accuracy · Storage limitation · Integrity & confidentiality · Accountability.
- **6 lawful bases:** consent · contract · legal obligation · vital interests · public task · legitimate interests. ⚠️ Consent is only one of six.
- ⭐ **Right to be forgotten:** you can demand deletion if the data is no longer needed, you withdraw consent, you object, it was processed unlawfully, a law requires it, or it was collected from you as a child.
- ⭐ **DPO** (Data Protection Officer): required for public bodies and for large-scale monitoring or sensitive data. Job: advise · monitor compliance · advise on impact assessments · work with the regulator · be the contact point.
- **Numbers:** breach → regulator within **72 h** · child = under **16** · fine up to **€20 m or 4%** of turnover.

### DPDP Act 2023 (India) ⭐⭐ · 4 min

- Act 22 of 2023, covers **digital** personal data. Rules notified Nov 2025; most duties apply from May 2027.
- **Words:** Data **Principal** = the person · Data **Fiduciary** = decides why/how (GDPR's controller) · Data Processor · **Consent Manager** · **Significant** Data Fiduciary (big/risky) · Data Protection **Board** (the regulator).
- ⭐ **Personal data breach** = any unauthorised processing, or accidental disclosure, use, alteration, destruction or loss of access, that compromises confidentiality, integrity or availability.
- ⭐ **Fiduciary duties:** reasonable security safeguards (**prevent**) · tell the **Board and every affected person** about a breach (**report**) · keep data accurate · erase it when the purpose ends or consent is withdrawn · run a grievance system · stay responsible for its processors.
- **Consent** must be free, specific, informed, unconditional and unambiguous, given by a clear "yes", and as easy to withdraw as to give. **Legitimate uses** need no consent: data you volunteered, State benefits, legal duty, medical emergency, epidemic, disaster, employment.
- **4 rights** ("**A** **C**at **G**ets **N**ine lives"): **A**ccess · **C**orrection & erasure · **G**rievance redressal · **N**ominate someone.
- ⭐ **5 duties of the Principal:** follow the law · don't impersonate · don't hide information for government IDs · no false complaints · give only true information when asking for corrections. Fine: ₹10,000.
- **Children:** under **18** → parental consent; no tracking or targeted ads.
- **Fines:** **₹250 cr** (no security) · ₹200 cr (breach not reported; children) · ₹150 cr (SDF) · ₹50 cr (anything else).

| | GDPR | DPDP |
|---|---|---|
| Legal grounds | 6 bases | consent + legitimate uses |
| Rights | 8 | 4 (no portability) |
| Child | under 16 | under 18 |
| Max fine | €20 m / 4% | ₹250 crore |

---

## 🟧 0:16–0:31 · Unit 2: Security and crypto

### CIA + 2 ⭐⭐ (7 marks in both papers) · 3 min

| Goal | Meaning | Broken by |
|---|---|---|
| **Confidentiality** | only authorised people see it | eavesdropping, leaks |
| **Integrity** | no improper changes | modification |
| **Availability** | works when needed | DoS, ransomware |
| **Authenticity** | genuine: users and sources are who they claim | masquerade |
| **Accountability** | every action traced to someone (logs) | shared logins |

- **How the extra two complement CIA:** CIA protects the data. Authenticity protects trust in the **source**: a secret, unaltered message can still come from an impostor. Accountability lets you **trace** what happened after a breach, which gives non-repudiation, deterrence, intrusion detection and legal action.
- Diagram for "objectives of cybersecurity":

```text
          Confidentiality
                /\
               /  \
              /    \
     Integrity ──── Availability

  + Authenticity  + Accountability
```

### Attacks ⭐⭐ · 3 min

- **Threat** = a possible danger · **attack** = an actual attempt · **breach** = data actually exposed.
- **Passive** (only watches): release of message contents · traffic analysis. Mnemonic: passive people just **R**e**T**weet. Hard to detect, so **prevent** (encrypt).
- **Active** (changes, fakes or blocks): **M**asquerade · **R**eplay · **M**odification · **D**enial of service. Mnemonic: "**Mr MD** is active". Hard to prevent, so **detect and recover**.
- ⭐ Masquerade → **active** (a fake identity is inserted). Replay → **active** (a resent message causes an unauthorised effect, like a double payment).

### Security services ⭐ · 1 min

A **service** is *what* protection you get; a **mechanism** is *how*. X.800 services: **authentication** (who you are, where data came from) · **access control** · **confidentiality** (encryption) · **integrity** (hash/MAC) · **non-repudiation** (signature) · **availability**.

### Breaches · 1 min

Causes: hacking, phishing, weak passwords, insiders, malware, human error, unpatched software. Impact: identity theft and fraud for people; fines, lawsuits and lost trust for companies.

### Crypto: symmetric vs asymmetric ⭐ · 3 min

Plaintext + key → ciphertext. The algorithm can be public; only **the key** is secret.

| | Symmetric | Asymmetric |
|---|---|---|
| Keys | 1 shared secret | public + private pair |
| Speed | fast | slow |
| Sharing keys | hard: n people need n(n−1)/2 keys | easy: publish the public key |
| Non-repudiation | no | yes |
| Example | AES (128/192/256-bit) | RSA (2048-bit), ECC |

- **The rule:** encrypt with the **receiver's public** key → secrecy. Sign with **your private** key → proof it's you.
- Real life is **hybrid**: RSA shares a session key, then AES encrypts the data (that's HTTPS).

### Hashing ⭐⭐ · 2 min

- A fingerprint: any input → fixed-length output (SHA-256 = 64 hex characters). One-way. Change 1 bit and it's completely different.
- **Properties:** variable input · fixed output · fast · **preimage resistant** (can't get the input back from the hash) · second-preimage resistant · collision resistant (can't find two inputs with the same hash) · **pseudorandom** (output looks random).
- ⭐ **Uses:** message integrity (hash + key = MAC; recompute and compare) · digital signatures (sign the short hash) · passwords (salt + slow hash).
- ⚠️ Hashing ≠ encryption (no key, can't be reversed) and ≠ anonymization (the same input gives the same hash, so records stay linkable).

### Digital signatures + certificates ⭐⭐ · 2 min

```text
SIGN:   message ─► hash ─► encrypt with sender's PRIVATE key = signature
VERIFY: hash(message) == decrypt(signature, sender's PUBLIC key) ?  ✅ / ❌
```

- Gives authentication + integrity + non-repudiation. ⚠️ **Not** confidentiality.
- ⭐ **Can it be forged? No.** You'd need the private key, which can't be worked out from the public key, and any change to the message breaks the hash. Only possible if the key is stolen or a weak hash is used.
- ⭐ **Certificate** = an identity + its public key, **signed by a CA** (format X.509). It proves the key really belongs to that person, which stops impersonation, makes HTTPS work, and lets a stolen key be revoked.

---

## ☕ 0:31–0:34 · Break

Stand up, drink water, no phone. Three minutes.

---

## 🟩 0:34–0:46 · Unit 3: Harms and anonymization

### Harms ⭐ · 3 min

- People fear: loss of control · identity theft and fraud · nuisance marketing · discrimination by insurers or the government.

| | Insecure use | Imprecise use |
|---|---|---|
| What | unauthorised or illegal (theft, leaks) | legal use done **badly** (a wrong algorithm) |
| Law covers it? | yes | mostly **no**: it checks purpose, not accuracy |
| Example | stolen card data | 3 of 4 melanoma apps missed 30%+ of cancers |

- To judge harm you need **outcomes**: false-positive and false-negative rates.
- ⭐ **Consumer vs data protection:** the split says data protection handles insecure use, and consumer bodies judge whether a legal use is harmful. The book (Taylor) argues **against** the split: it isn't how the public sees it, it's confusing, and the expertise overlaps.
- ⭐ **Problems users face:** identity theft · discrimination · nuisance ads · loss of control · wrong decisions about them · higher prices.

### Anonymization ⭐⭐ · 4 min

- **Definition:** modify data so it no longer resembles the original but keeps its meaning and format. **Keep the facts, cut the link to the person.**
- **Recipe:** EI → remove · QI → generalize or perturb · SD → keep.
- ⭐ **Why do it?** data mining and analysis · app testing · business operations (BPO) · app support · auditing and reporting. Also the law, and the risk of re-identification.
- ⭐ **Why a perfect privacy-utility balance is impossible:** the usefulness lives in QI↔SD links, and protecting privacy means distorting the QIs · you can't know what the attacker already knows · there's no single measure for either. Example: HIPAA removes admission dates, which kills treatment-timing studies.
- ⚠️ Pseudonymization (reversible with a key) ≠ anonymization (not reversible).

### Methods of protecting data ⭐ (8 marks) · 2 min

| Method | What it does | Example | Catch |
|---|---|---|---|
| Cryptography | encrypt | encrypted database | can't be analysed; a leaked key = total loss |
| Anonymization | change values, keep the meaning | age 23 → 20–30 | privacy vs utility |
| Tokenization | swap for a same-format token | card number → token | tokens are useless for analysis |

### Techniques · 1 min

- Masking (`XXXX3210`) · generalization (age → range) · perturbation (noise) · swapping · tokens.
- **k-anonymity:** everyone hides in a group of at least k (fails if the whole group has the same disease) → **l-diversity:** at least l different sensitive values per group → **t-closeness:** each group's distribution stays close to the whole table's.
- **Differential privacy:** add noise to query answers; a smaller ε means more privacy. Today's gold standard.

### Challenges by data type ⭐⭐ · 2 min

| Data | Main challenges |
|---|---|
| Multidimensional (tables) ⭐ | QI/SD boundary unclear · high dimensionality · clusters in SD · privacy vs utility |
| Transaction (shopping baskets) | high dimensionality + sparse data |
| Longitudinal (repeat visits) | keep clusters, correlations and time order |
| Graph (social networks) | identity/link/content disclosure; the structure itself identifies people |
| Time series ⭐ | high dimensionality · keep mean/variance · support range and pattern queries · stop linkage |

⭐ *Multidimensional answer:* EI masked, QI anonymized, SD kept, then the 4 challenges.

---

## 🟪 0:46–0:54 · Unit 4: Surveillance, ethics, bias

### Model surveillance system ⭐⭐ (7–8 marks in both papers) · 3 min

```text
1 DEFINE ──► 2 IDENTIFY ──► 3 INTERVENE
   ▲                             │
   │                             ▼
5 TEST ERROR RATE ◄── 4 OBSERVE OUTCOMES
```

1 **Define** what to predict → 2 **Identify**: collect data, sort people → 3 **Intervene**: act on each group → 4 **Observe** what really happened → 5 **Test** false positives and false negatives.

- Steps 2–3 = intervention; 4–5 = monitoring. Net benefit = good predictions − the cost of errors. Negative = net harm.
- Example: breast screening was assumed helpful, but Cochrane (2013) found it may do more harm than good, because of false positives.

### Ethics ⭐ · 3 min

- **Legal ≠ ethical.** The law asks "lawful purpose and consent?" Ethics asks "is it good for people?"
- **Consent fails:** too complex · take it or leave it · asks for too much · hidden inferences · false assurance. The fix: consent **and** oversight, both based on outcome data.
- ⭐ **Ethical principles for collecting data:** collect only what's needed · be transparent and get real consent · no surprise reuse · keep it secure and delete it when done · test for bias and publish accuracy · be accountable.
- ⭐ **Law vs ethics:** law = State rules, mandatory, with penalties; it's the minimum. Ethics = moral principles, voluntary, above the minimum. Example: a DPDP fine (law) vs responsibly reporting a bug you found (ethics).

### Bias ⭐ · 2 min

- **Bias** = the flaw in the data or model · **discrimination** = the unfair result.
- Sources: historical data · groups missing from the data · bad proxies (pincode standing in for caste) · feedback loops.
- The book's point: a model worse for one group may be illegal; a model bad for **everyone** is usually legal.
- ⭐ *Healthcare case (data skewed toward rich patients):* (i) not ethical, because the data isn't representative; (ii) the model learns the majority, so its errors are higher for minorities, which means worse care; (iii) fixes: representative or re-weighted data · accuracy per group · drop proxies · human review · keep monitoring.

---

## 🎯 0:54–1:00 · Self-test (cover the right column)

| Question | Answer |
|---|---|
| Privacy vs security? | security = how to protect; privacy = should we use it at all |
| Privacy vs anonymity? | know who, not the fact · know the fact, not who |
| Is an IP address PII? | yes: linkable to a person or device |
| Email ID: EI or QI? | QI in the book (arguably EI) |
| CIA + 2? | confidentiality, integrity, availability + authenticity, accountability |
| Replay attack: active or passive? | active |
| The 2 passive attacks? | release of message contents, traffic analysis |
| Which key signs? Which verifies? | private signs, public verifies |
| Does a signature give confidentiality? | no |
| Preimage resistance? | you can't get the input back from the hash |
| 3 methods of protecting data? | cryptography, anonymization, tokenization |
| EI / QI / SD in anonymization? | remove / generalize / keep |
| Insecure vs imprecise use? | illegal use vs legal use done badly |
| The 5 surveillance steps? | define, identify, intervene, observe outcomes, test error rate |
| DPDP rights? | access, correction/erasure, grievance, nominate |
| DPDP child age · max fine? | 18 · ₹250 crore |
| GDPR breach deadline · max fine? | 72 h · €20 m or 4% |

**Done.** 🎉 Practicals (ciphers, SHA-256, leaked-password check, brute force, signatures, audit, compliance) and their tested code are in the [full notes](Data_Privacy_Full_Notes.md).
