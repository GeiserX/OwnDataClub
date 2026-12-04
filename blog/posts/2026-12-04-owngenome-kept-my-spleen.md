---
title: The operation that could have killed me, and how my own data stopped it
date: 2026-12-04
description: I was weeks away from having my spleen removed. For people with the blood disorder I didn't know I had, that operation is followed by clots, strokes and lifelong blood thinners. Here's how reading my genome and twelve years of lab reports with an AI found it in time.
---

On 24 September 2026 a haematologist told me that the operation I had been preparing for over a year was off. It wasn't postponed. It was **strongly contraindicated**, and blood thinners would not make it safe. I asked twice, and twice the answer was no.

The operation was a splenectomy, the removal of my spleen. People with the condition I turned out to have don't do well after that operation. In the largest study of them, 12 of 16 who had the operation went on to develop blood clots: in the vein that feeds the liver, in the lungs, in the brain. These are the clots that kill people. Until a few weeks before that visit, nobody, me included, knew I had the condition.

This is how I found out, and why I believe my own data, and an AI that could read all of it, saved my life.

## A lump nobody worried about

In April 2024 I went for an abdominal ultrasound about something else. The report had one extra line: the spleen looked a little large, with a lesion the radiologist could not quite make out.

Two years and several scans later, that line had a name. It was a **splenic hamartoma**, a benign growth made of the spleen's own tissue. Nobody has ever reported a hamartoma turning malignant. Mine, though, was big, almost 5 cm, and the report placed it at the hilum, where the main vessels enter the spleen. Because of where it was, the answer was always the same. I asked several surgeons, and every one of them told me the best option was to take out the whole spleen.

By December 2025 the plan was in motion. I had the vaccines you need before a splenectomy. A haematologist signed that there was no blood reason against the operation. Then a bad chest infection put me in hospital for four days, and the date slipped. (I believe the vaccines themselves set it off. Maybe I'll tell that story another day.)

I decided to use the delay. I wanted to understand what I was about to give up before I gave it up.

## Asking my own data what to test

At the time I was reading my genome with an AI. I had my DNA data, a pile of lab reports going back to 2012, and a lot of questions. That work became [OwnGenome](https://owndata.club/projects/owngenome/), an app that runs on your own machine and lets an AI read your whole genome together with your medical records.

![The OwnGenome report for a demo person: what to act on, what to tell a prescriber, and what is only worth a look](../images/owngenome-report.jpg)

*An OwnGenome report, on demo data. It starts with what needs a doctor, then what a prescriber should know, then what is only worth a look.*

One evening I asked it something simple: *given my DNA and my blood tests, what should I ask my doctor to test that nobody has tested yet?*

One of its answers was **haptoglobin**. I had never heard the word. In twelve years of blood work nobody had ever measured it. Haptoglobin is the protein that mops up haemoglobin when red blood cells break apart. When it disappears, the usual reason is that red cells are being destroyed faster than normal.

In August 2026 the result came back: **below 10 mg/dL, too low to measure. Effectively zero.** A clean repeat six days later read the same.

## The pattern that was there all along

That zero sent the AI back through everything. It read about 200 PDFs of my lab reports from 2012 on, line by line. (Well, the AI did the reading. I mostly watched.) The same picture came up again and again:

- **MCHC above range on 13 different blood tests**, across several labs and analysers, from the age of 18. MCHC measures how densely packed with haemoglobin the red cells are.
- **High reticulocytes on three separate occasions.** Reticulocytes are young red cells; the bone marrow sends more of them out when it has to replace cells that die early.

My red cells were breaking down too early, and my marrow kept up so well that I never became anaemic. Nothing in a single report looked alarming. Only all of them side by side did.

The genome added the last piece. In **PIEZO1**, the gene for a channel that controls how much water a red cell keeps, I carry one very rare change. Fewer than 1 in 30,000 people carry it. On its own it is classed as a variant of uncertain significance, so it proves nothing. Next to twelve years of blood work, it pointed straight at one condition.

## Why this matters: the clots

At the end of August I took everything to my family doctor in one file: the lab series, the haptoglobin, the variant, and what it could mean. The referral went to haematology at my public hospital. They ran a full haemolysis study and gave it a name: **hereditary xerocytosis**. It is a condition in which red cells lose water and turn stiff and dense. It has two known genetic forms. Mine is the common one, where the PIEZO1 channel stays open too much.

In xerocytosis the spleen does a quiet, vital job: it filters those stiff cells out of the blood. The usual explanation is that, without the spleen, those cells stay in circulation and the blood clots far more easily. The medical literature is blunt about what follows.

In the largest series published, 12 of 16 people with xerocytosis who had their spleen removed went on to have 19 thrombotic events between them. There were clots in the portal vein, strokes, and clots in the lungs that turned into chronic pulmonary hypertension. The four people in that series with the rarer form, caused by the KCNN4 gene, had no clots after the operation. All eight with a confirmed PIEZO1 change, the form I have, had clots; so did the four who were never genotyped [(Picard et al., 2019)](https://pubmed.ncbi.nlm.nih.gov/30655378/). The European guideline for these red-cell disorders advises against splenectomy in xerocytosis, and 100% of its experts agreed [(Iolascon et al., 2017)](https://pubmed.ncbi.nlm.nih.gov/28550188/).

That is the operation I was weeks away from. And I wanted it. The hamartoma isn't silent: I feel it. The area around my spleen aches and bothers me most days, and taking the spleen out looked like the way to make that stop.

I'd rather live with that ache. In the study above, every patient with my form of the condition had clots after the operation. A sore side is something I can put up with. A clot in my portal vein, my lungs or my brain is not.

## My father's eye

There is one more piece, and it is the one that hits hardest.

When my father was 55, he had a thrombosis in the central artery of the retina of his right eye. Nobody could explain why. He was put on aspirin for the rest of his life, and that was it.

My father died in 2023 of a myelodysplastic syndrome, a cancer of the bone marrow. After my diagnosis I got hold of his old records. His blood tests from 2010 show the same dense red cells as mine. He never had a genetic test, so this isn't proof, but my genome had already pointed to his side of the family as the most likely source of the variant. I am convinced he had the same condition, and that it was behind that clot in his eye, even with his spleen in place.

And this is the part I still can't get over. A few months after his death, in January 2024, haematologists in the Spanish public health system looked at my blood, precisely because of what had happened to him. The high reticulocytes were right there in their report. So was the high MCHC. Together they are the classic picture of what we both had.

Their explanation was that I was young. Young blood, they said, makes a lot of reticulocytes, and everything was normal. Nobody ordered a haptoglobin. They sent me home.

If it had been up to them, nothing would have changed. The hamartoma would have gone to surgery, and I would have faced the same risk as the people in that study.

## Why I keep building OwnGenome

The hamartoma is still there, and still growing slowly. The ache is still there too. I'll live with both.

What I won't forget is how I got here. I didn't find this because I'm a doctor or because I was lucky. I found it because I had my own data in my hands, all of it, and a way to act on it: my genome, twelve years of blood tests, and an AI that could read them together and tell me what to ask next. A haptoglobin test I'd never heard of. A pattern spread across 200 reports. A link to my father that nobody had ever made.

The doctors made the diagnosis, and they said the hard no. But I was the one who walked in with the file.

So I owe a real thank-you to AI, and to OwnGenome. That's why I keep working on it so hard, release after release. It isn't a toy for geneticists. It's a tool for ordinary people, like me, who have their own data and deserve to understand it. It runs on your own machine, because your genome and your medical history are the most private data you will ever have.

Mine saved my life.

![OwnGenome's 3D genome explorer, zoomed in to single bases at the UGT1A1 promoter of a demo genome](../images/owngenome-3d-explorer.jpg)

*Coming next to OwnGenome: a 3D explorer that zooms from the cell nucleus down to single DNA letters. Here it shows a demo genome at the UGT1A1 gene, the one behind Gilbert's syndrome.*

If you want to try it on your own data:

- [The OwnGenome project page](https://owndata.club/projects/owngenome/)
- [Getting started](https://geiserx.github.io/OwnGenome/getting-started/)
- [The code, open source, on GitHub](https://github.com/GeiserX/OwnGenome)

*This is my story, not medical advice. If something here sounds familiar, take your own data to your own doctor.*
