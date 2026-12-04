---
title: How reading my own genome kept me from losing my spleen
date: 2026-12-04
description: A benign lump, a surgery date, and a blood test an AI asked for. How the work that became OwnGenome led to a diagnosis that made the operation too dangerous to do.
---

In April 2024 I went for an abdominal ultrasound about something else. The report had one extra line: the spleen looked a little large, with a lesion the radiologist could not quite make out.

Two years and several scans later, that line had a name. It was a **splenic hamartoma**, a benign growth made of the spleen's own tissue. Hamartomas almost never cause trouble. Nobody has ever reported one turning malignant. Mine, though, was big, almost 5 cm, and the report placed it at the hilum, where the main vessels enter the spleen. Because of where it was, the surgeons saw one clean option: take out the whole spleen.

By December 2025 the plan was in motion. I had the vaccines you need before a splenectomy. A haematologist signed that there was no blood reason against the operation. Then a bad bronchitis put me in hospital for four days, and the date slipped.

I used that delay. I wanted to understand what I was about to give up before I gave it up.

## Asking my own DNA what to test

At the time I was reading my genome with an AI. I had my DNA data, a pile of lab reports going back to 2012, and a lot of questions. That work became [OwnGenome](https://owndata.club/projects/owngenome/), an app that runs on your own machine and lets an AI read your whole genome together with your medical records.

One evening I asked it something simple: *given my DNA, what should I ask my doctor to test?*

Its first answer was **homocysteine**. My genome carries variants in three genes of the methylation pathway (MTHFR, COMT and BHMT), and these genes affect how the body clears homocysteine. In all my years of blood work nobody had ever measured it. In March 2026 I took the list to my doctor. Homocysteine came back high, 13.5 µmol/L, and folate came back below range.

A modest result. The real change was the habit it started: from then on, every blood test I asked for had a reason written next to it.

## The pattern that was there all along

Over the summer I kept going. I had my own whole genome sequenced, and in August 2026 a panel came back with a value I had never seen before. **Haptoglobin was below 10 mg/dL**, too low to measure. Haptoglobin is the protein that mops up haemoglobin when red blood cells break apart. When it disappears, the usual reason is that red cells are being destroyed faster than normal. A clean repeat a week later read the same.

So we went back through everything. The AI and I read about 200 PDFs of lab reports from 2012 on, line by line, and the same picture came up again and again:

- **MCHC above range on 13 different blood tests**, across several labs and analysers, from the age of 18. MCHC measures how densely packed with haemoglobin the red cells are.
- **High reticulocytes on three separate occasions.** Reticulocytes are young red cells; the bone marrow sends more of them out when it has to replace cells that die early.
- In hindsight, the low folate fit too. A body that makes red cells faster burns through folate faster.

My red cells were breaking down too early, and my marrow kept up so well that I never became anaemic. Nothing in a single report looked alarming. Only all of them side by side did.

The genome added the last piece. In **PIEZO1**, the gene for a channel that controls how much water a red cell keeps, I carry one very rare change. Fewer than 1 in 30,000 people carry it. On its own it is classed as a variant of uncertain significance, so it proves nothing. Next to twelve years of blood work, it pointed straight at one condition.

## The test I had in 2024

Here's the part that still makes me shake my head.

My father died in 2023 of a myelodysplastic syndrome, a cancer of the bone marrow. A few months later, in January 2024, the public health system ran an extended blood workup on me, haematology included. The high reticulocytes are in that report. So is the high MCHC. Together they are the classic picture of what I actually have. Nobody joined the dots. Each number sat a little outside its range, in a report about something else, and the hamartoma went on towards surgery.

Later I also got my father's old records. His blood tests from 2010 show the same dense red cells. It is one lab and one set of tests, so it isn't proof, but it is very likely where my variant came from.

## The sentence that cancelled the operation

At the end of August I took everything to my family doctor in one file: the lab series, the haptoglobin, the variant, and what it could mean. The referral went to haematology at my public hospital. They ran a full haemolysis study, and on 24 September 2026 they gave it a name: **hereditary xerocytosis**. It is a condition in which red cells lose water and turn stiff and dense. It has two known genetic forms. Mine is the common one, where the PIEZO1 channel stays open too much.

Then came the sentence that matters. **With xerocytosis, removing the spleen is contraindicated.** I asked whether blood thinners would change that. The answer was no, and they said it twice.

The medical literature is blunt about why. In the largest series published, 12 of 16 people with xerocytosis who had their spleen removed went on to have 19 thrombotic events between them. Some were clots in the portal vein, some were strokes, and some were clots in the lungs. The four people in that series with the rarer form, caused by the KCNN4 gene, had no clots at all after the operation. The clots came in the other group, the one I belong to [(Picard et al., 2019)](https://pubmed.ncbi.nlm.nih.gov/30655378/). The European guideline for these red-cell disorders advises against splenectomy in xerocytosis, and 100% of its experts agreed [(Iolascon et al., 2017)](https://pubmed.ncbi.nlm.nih.gov/28550188/).

So the operation I had been weeks away from was the wrong one for my body, and possibly a dangerous one. It was meant to remove a benign lump, and it could have left me with clots for life.

## Where I am now

The hamartoma stays. My last MRI, in September 2026, measured it at 5.0 cm, 1 mm more than eight months earlier, and the radiologist called it uncomplicated. I'll keep watching it with an MRI now and then. My haemolysis is mild, and the plan is a blood test and a visit once a year.

And I've learned something I'll carry for the rest of my life: **my spleen is not something I get to give up.** I'll keep it, whatever it takes.

## What I take from this

I don't think an AI replaces a doctor. The diagnosis came from haematologists who ran the right tests and said a hard no. What changed my story was everything before that visit:

- **All my data was in one place**: my genome and twelve years of lab reports, read together instead of one appointment at a time.
- **A tool read all of it at once** and saw a pattern no single report could show.
- **I could keep asking the next question**, and then the one after that, until I walked into the clinic with a file instead of a feeling.

That is why OwnGenome exists, and why it runs on your own hardware. Your genome and your medical history are the most private data you will ever have, and they may also be the most useful. Mine may well have saved my life.

*This is my story, not medical advice. If something here sounds familiar, take your own data to your own doctor.*
