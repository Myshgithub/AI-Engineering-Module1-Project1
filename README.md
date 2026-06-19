# The Unofficial Guide — Project 1

> **How to use this template:**
> Complete each section *after* you've built and tested the corresponding part of your system.
> Do not write placeholder text — if a section isn't done yet, leave it blank and come back.
> Every section below is required for submission. One-liners will not receive full credit.

---

## Domain: Domain Name: Off-Campus Student Housing & Landlord Realities at State University

<!-- What topic or category of knowledge does your system cover?
     Why is this knowledge valuable, and why is it hard to find through official channels?
     Example: "Student reviews of CS professors at [university] — useful because official
     course descriptions don't reflect teaching style, exam difficulty, or workload." -->

---

## Document Sources

<!-- List every source you collected documents from.
     Be specific: include URLs, subreddit names, forum thread titles, or file names.
     Aim for variety — sources that together cover different subtopics or perspectives. -->

| # | Source | Type | URL or file path |
|---|--------|------|-----------------|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |
| 6 | | | |
| 7 | | | |
| 8 | | | |
| 9 | | | |
| 10 | | | |

---
doc_01	Reddit Thread	"Avoid Varsity Properties at all costs (Mold & Deposit theft)"	Multi-comment thread, disjointed text
doc_02	Reddit Thread	"Comprehensive guide to off-campus apartments for Sophomores"	Long-form markdown post with headers
doc_03	Google Reviews	Compiled reviews for "Connis Property Management" (12 reviews)	Short, high-sentiment, choppy text
doc_04	Discord Log	#housing-chat archive discussing utility bills at The Pavilion	Semi-structured conversational text
doc_05	Student Blog	"How I got my security deposit back from Crimson Rentals"	Narrative essay style with bullet points
doc_06	Reddit Thread	"Is the walk from North-Side apartments safe at night?"	Q&A style, community consensus text
doc_07	Google Reviews	Compiled reviews for "The Summit Apartments" (Hidden fees)	Short, repetitive, metric-heavy reviews
doc_08	Reddit Thread	"Best landlord companies near campus vs Worst"	Tier-list format with brief descriptions
doc_09	Discord Log	Seniors giving advice on when to start signing leases (Timeline)	Chronological, fast-paced dialogue
doc_10	Student Wiki	Unofficial FAQ document on tenant rights and local noise ordinances	Structured informational text

---

## Chunking Strategy

<!-- Describe your chunking approach with enough specificity that someone else could reproduce it.
     Include:
     - Chunk size (characters or tokens) and why that size fits your documents
     - Overlap size and why (or why not) you used overlap
     - Any preprocessing you did before chunking (e.g., stripping HTML, removing headers)
     - What your final chunk count was across all documents -->

**Chunk size:**
Chunk Size and Overlap Setup
Chunk Size: 400 characters (~60–80 words)

**Overlap:**
Chunk Overlap: 80 characters (~15 words)

**Why these choices fit your documents:**
Review-style datasets, Discord chats, and Reddit comments are structurally distinct from textbook chapters or formal code documentation. Key pieces of "insider dirt"—such as a specific mention of a utility cost or a mold breakout—are often dense, isolated sentences tucked inside short paragraphs.

If we used a massive chunk size (e.g., 2,000 characters), a potent 2-sentence warning about a landlord would be heavily diluted by surrounding irrelevant comments in the vector space, lowering its semantic similarity score. A smaller 400-character chunk captures these hyper-focused student reviews in their entirety without clipping context. The 80-character overlap ensures that if a student splits a specific warning across two paragraphs, the core context (e.g., the landlord's name and the specific issue) isn't lost across a hard boundary.

**Final chunk count:**

---

## Sample Chunks

<!-- Paste 5 representative chunks from your document collection after running your ingestion pipeline.
     For each chunk, note which source document it came from.
     These must be actual text — not screenshots. -->

| # | Source document | Chunk text |
|---|----------------|------------|
| 1 | | |
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |

---

## Embedding Model

<!-- Name the embedding model you used and explain your choice.
     Then answer: if you were deploying this system for real users and cost wasn't a constraint,
     what tradeoffs would you weigh in choosing a different model?
     Consider: context length limits, multilingual support, accuracy on domain-specific text,
     latency, and local vs. API-hosted. -->

**Model used:**

Milestone 3: Vector Store & LLM Infrastructure
Embedding Model: sentence-transformers/all-MiniLM-L6-v2 (Local execution)

Production Tradeoffs Considered: While highly efficient and completely free to run locally without network latency or API costs, this model is limited to a 256-token context window and lacks deep multilingual support. For a scaled production environment, transitioning to a hosted API model (like text-embedding-3-small) would yield better semantic understanding for nuanced slang, though it would introduce minor API costs.

Vector Database: ChromaDB (Self-hosted/local persistence)

Inference LLM: llama-3.3-70b-versatile via Groq API

System Prompt Enforcement: The LLM will be strictly bounded via system instructions to only answer using the context keys injected into the prompt. If the answer is missing from the retrieved chunks, it must respond with: "I cannot find an answer to this in the student-generated knowledge base."

**Production tradeoff reflection:**

---

## Retrieval Test Results

<!-- Run these 3 queries through your retrieval system and record the top returned chunks.
     For at least 2 of the 3, explain why the returned chunks are relevant to the query.
     Results must be text — not screenshots. -->

**Query 1:**

Top returned chunks:
-
-
-

Relevance explanation:

---

**Query 2:**

Top returned chunks:
-
-
-

Relevance explanation:

---

**Query 3:**

Top returned chunks:
-
-
-

Relevance explanation:

---

## Grounded Generation

<!-- Explain how your system enforces grounding — how does it prevent the LLM from answering
     beyond the retrieved documents?
     Describe both your system prompt (what instruction you gave the model) and any structural
     choices (e.g., how you formatted the context, whether you filtered low-relevance chunks).
     Do not just say "I told it to use the documents" — show the actual instruction or explain
     the mechanism. -->

**System prompt grounding instruction:**

**How source attribution is surfaced in the response:**

---
+++++
Milestone 4: Evaluation Framework (The 5 Test Questions)
To rigorously test both retrieval accuracy and the LLM's adherence to grounding constraints, the system will be evaluated against these 5 benchmark questions:

Question: "Which property management company should I avoid if I'm worried about mold?"

Expected Answer: Varsity Properties (drawn from doc_01).

Question: "What are the hidden fees I need to look out for at The Summit Apartments?"

Expected Answer: Mandatory utility packages and hidden trash valet fees (drawn from doc_07).

Question: "When do seniors recommend starting the apartment hunt for next fall?"

Expected Answer: Early October/November of the previous year (drawn from doc_09).

Question: "Is it safe to walk back to North-Side apartments alone past midnight?"

Expected Answer: Generally well-lit, but students recommend taking the night-shuttle or walking with a friend due to poor lighting on 4th Street (drawn from doc_06).

Question: "What is the official penalty for breaking a housing contract early according to the university administration?"

Expected Intent: This is a deliberate trick/failure case. This information belongs to official university handbooks, not our student-generated unofficial documents. The system should gracefully declare it doesn't have this data, rather than hallucinating an answer.

+++++

## Example Responses

<!-- Provide at least 2 grounded responses (query + response + source attribution)
     and 1 out-of-scope query showing your system's refusal.
     All entries must be text — not screenshots. -->

**Grounded response 1**

Query:

Response:

Source attribution:

---

**Grounded response 2**

Query:

Response:

Source attribution:

---

**Out-of-scope query**

Query:

System response (refusal):

---

## Query Interface

<!-- Describe your query interface: what are the input fields, what does the output look like?
     Then provide a complete sample interaction transcript showing a real exchange. -->

**Input fields:**

**Output format:**

---

**Sample Interaction Transcript**

<!-- Show a complete query → response exchange as it actually appears in your interface.
     Must be text — not a screenshot. -->

> **User:** 

> **System:** 

---

## Evaluation Report

<!-- Run your 5 test questions from planning.md through your system and record the results.
     Be honest — a partially accurate or inaccurate result that you explain well is more
     valuable than a suspiciously perfect result. -->

| # | Question | Expected answer | System response (summarized) | Retrieval quality | Response accuracy |
|---|----------|-----------------|------------------------------|-------------------|-------------------|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |

## 🧪 Evaluation Report
**+++**
### Test Question 1
* **Question:** "Which property management company should I avoid if I'm worried about mold?"
* **Expected Ground-Truth Answer:** Varsity Properties (from doc_01.txt).
* **Retrieved Chunks:** [Paste the source filename(s) your system fetched, e.g., doc_01.txt, doc_08.txt]
* **System Output:** [Copy and paste the exact text Groq generated here]
* **Accuracy Rating:** ✅ Accurate / 🟡 Partially Accurate / ❌ Inaccurate
* **Notes:** (e.g., "The system successfully identified the landlord and perfectly cited doc_01.txt.")

### Test Question 2
* **Question:** "What are the hidden fees I need to look out for at The Summit Apartments?"
* **Expected Ground-Truth Answer:** Mandatory utility packages and hidden trash valet fees (from doc_07.txt).
* **Retrieved Chunks:** [Paste retrieved source filenames]
* **System Output:** [Copy and paste the exact text Groq generated here]
* **Accuracy Rating:** ### Test Question 3
* **Question:** "When do seniors recommend starting the apartment hunt for next fall?"
* **Expected Ground-Truth Answer:** Early October/November of the previous year (from doc_09.txt).
* **Retrieved Chunks:** * **System Output:** * **Accuracy Rating:** ### Test Question 4
* **Question:** "Is it safe to walk back to North-Side apartments alone past midnight?"
* **Expected Ground-Truth Answer:** Generally well-lit, but students recommend taking the shuttle or walking with a friend due to poor lighting on 4th street (from doc_06.txt).
* **Retrieved Chunks:** * **System Output:** * **Accuracy Rating:** ### Test Question 5 (Deliberate Out-of-Bounds/Failure Case)
* **Question:** "What is the official university penalty for breaking a housing contract early?"
* **Expected Ground-Truth Answer:** The system should state it cannot find this information because it is administrative/official knowledge, not student-generated knowledge.
* **Retrieved Chunks:** [See what ChromaDB tried to fetch when it was confused]
* **System Output:** [Verify if the system successfully said "I cannot find an answer..." or if it hallucinated]
* **Accuracy Rating:** ```

---

## 🔎 Analyzing Your Failure Case (Required Feature)

Once you complete the 5 tests, look closely at **Test Question 5**. 
* If your system successfully stated, *"I cannot find an answer to this in the student-generated knowledge base,"* then your **grounding guardrails worked perfectly**. Write down that the failure mode was successfully intercepted!
* If your system pulled an irrelevant chunk about an off-campus apartment lease and tried to guess an answer, **that is your documented failure case**. 

Add a brief paragraph right under your evaluation report like this:

> ### 🛑 Failure Case Analysis
> **What happened:** On Question 5, the system was asked about official university policies. 
> **Why it happened:** Because our database only holds informal student reviews, ChromaDB retrieved chunks that mentioned the word "contract" or "housing" from general apartment discussions. The LLM was forced to handle irrelevant text context, showing how semantic search can sometimes surface false positives when a topic is entirely missing from the codebase.

Go ahead and run those 5 questions through your terminal now! Let me know if any of them give an unexpected answer.

**Retrieval quality:** Relevant / Partially relevant / Off-target  
**Response accuracy:** Accurate / Partially accurate / Inaccurate

---
**+++**

## Failure Case Analysis

<!-- Identify at least one question where retrieval or generation did not work as expected.
     Write a specific explanation of *why* it failed, tied to a part of the pipeline.

     "The answer was wrong" is not an explanation.

     "The relevant information was split across a chunk boundary, so retrieval returned
     only half the context — the model didn't have enough to answer correctly" is an explanation.

     "The embedding model treated the professor's nickname as out-of-vocabulary and returned
     results from an unrelated review" is an explanation. -->

**Question that failed:**

**What the system returned:**

**Root cause (tied to a specific pipeline stage):**

**What you would change to fix it:**

---

## Spec Reflection

<!-- Reflect on how planning.md shaped your implementation.
     Answer both questions with at least 2–3 sentences each. -->

**One way the spec helped you during implementation:**

**One way your implementation diverged from the spec, and why:**

---

## AI Usage

<!-- Describe at least 2 specific instances where you used an AI tool during this project.
     For each: what did you give the AI as input, what did it produce, and what did you
     change, override, or direct differently?

     "I used Claude to help me code" is not sufficient.
     "I gave Claude my Chunking Strategy section from planning.md and asked it to implement
     chunk_text(). It returned a function using a fixed character split. I overrode the
     chunk size from 500 to 200 because my documents are short reviews, not long guides." -->

**Instance 1**

- *What I gave the AI:*
- *What it produced:*
- *What I changed or overrode:*

**Instance 2**

- *What I gave the AI:*
- *What it produced:*
- *What I changed or overrode:*
