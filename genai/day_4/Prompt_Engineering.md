# Day 10 – Prompt Engineering Complete Notes

## What is Prompt Engineering?

Prompt Engineering is the process of designing, testing, refining, and optimizing prompts to guide LLMs toward desired outputs.

### Prompt Structure

```text id="kr5k1j"
Prompt = Instructions + Context + Constraints + Output Format
```

### Goal

Guide the model, not program the model.

---

# Prompt Engineering vs Traditional Programming

## Traditional Programming

Tell the computer HOW.

Example:

```text id="0q9nwv"
1. Read file
2. Parse data
3. Calculate result
4. Return output
```

## Prompt Engineering

Tell the AI WHAT.

Example:

```text id="rlwqg4"
Summarize this report in 3 bullet points.
```

The model figures out HOW.

---

# Evolution of Prompt Engineering

## GPT-2 Era

Characteristics:

* Next-word prediction
* Pattern completion
* In-context learning

Example:

```text id="t52df8"
English: Dog
French: Chien

English: Cat
French:
```

Model completes the pattern.

---

## Modern LLM Era

Characteristics:

* Instruction tuned
* Understands commands
* Better alignment

Example:

```text id="7zmb9a"
Translate Dog into French.
```

Training Pipeline:

```text id="1ajl5r"
Pretraining
→ Instruction Tuning
→ RLHF
```

---

# RLHF

## Reinforcement Learning from Human Feedback

Process:

```text id="xtmghv"
Model generates answers
→ Humans rank answers
→ Model learns preferred responses
```

Purpose:

* Better instruction following
* More helpful answers
* Safer responses
* Better alignment

Memory:

```text id="vztc5s"
Pretraining = Learn Language
Instruction Tuning = Follow Instructions
RLHF = Learn Human Preferences
```

---

# Core Components of a Prompt

## 1. Role

Who are you?

Example:

```text id="l1lr9q"
Act as a Senior Data Engineer.
```

Controls:

* Tone
* Expertise
* Perspective
* Depth

---

## 2. Objective / Instruction

What should you do?

Example:

```text id="98o6y3"
Analyze Databricks job failure.
```

---

## 3. Context

Information available.

Example:

```text id="4lj9qe"
Pipeline = Customer_Load
Error = HTTP 429
```

Purpose:

Reduce hallucinations.

---

## 4. Output Format

How should answer look?

Example:

```json id="r4x2l9"
{
  "root_cause":"",
  "impact":"",
  "fix":""
}
```

---

# Role vs Objective

## Role

Who are you?

Example:

```text id="4q4v09"
Act as a Databricks Architect.
```

## Objective

What should you do?

Example:

```text id="tq8ksu"
Design CDC Pipeline.
```

Memory:

```text id="um78u6"
Role = Identity
Objective = Task
```

---

# Success Criteria

Bad:

```text id="ltgrgl"
Make it better.
```

Good:

```text id="u7qyv8"
Rewrite in 50 words.
Use professional tone.
```

Good prompts are:

* Specific
* Measurable
* Testable

---

# Common Prompt Mistakes

## Too Vague

Bad:

```text id="9s5c3q"
Explain Spark.
```

Good:

```text id="a7ihfj"
Explain Spark to a SQL Server developer.
```

---

## Negative Instructions

Bad:

```text id="8k0fsn"
Don't be boring.
```

Good:

```text id="q32mfd"
Use energetic language.
```

---

## Multiple Tasks Together

Bad:

```text id="8m73s8"
Summarize, translate and analyze.
```

Good:

```text id="w4q2xw"
Step 1: Summarize
Step 2: Translate
Step 3: Analyze
```

---

# Convergent vs Divergent Tasks

## Convergent Tasks

One correct answer.

Examples:

* SQL generation
* Classification
* Data extraction
* Date conversion

Need:

```text id="vs6j7p"
High specificity
```

---

## Divergent Tasks

Many valid answers.

Examples:

* Story ideas
* Marketing slogans
* Brand names

Need:

```text id="y1lmrf"
Creative freedom
```

---

# Context Engineering vs Prompt Engineering

## Context Engineering

Find information.

Examples:

* Vector DB
* SQL
* Documents
* APIs

## Prompt Engineering

Tell model what to do with information.

Example:

```text id="u48v85"
Answer only from supplied documents.
```

Memory:

```text id="fqt5v0"
Context Engineering = Find Data
Prompt Engineering = Use Data
```

---

# Prompt Engineering Workflow

## Phase 1 – Rapid Prototyping

```text id="0n9x42"
Can AI solve this problem?
```

---

## Phase 2 – System Integration

Embed prompts into applications.

---

## Phase 3 – Evaluation

Test prompts against datasets.

---

## Phase 4 – Monitoring

Watch for prompt drift.

---

# Prompt Engineering vs Fine-Tuning

## Prompt Engineering

* Change prompt
* Fast
* Cheap
* Flexible

## Fine-Tuning

* Change model weights
* Expensive
* Requires training data

Rule:

```text id="6u6prn"
Prompt Engineering First
Fine-Tuning Later
```

---

# Agents

Traditional AI:

```text id="mlyf4q"
Question
→ Answer
```

Agent:

```text id="gm1n3o"
Question
→ Reason
→ Use Tool
→ Get Data
→ Answer
```

Examples:

* SQL Tool
* Search Tool
* Databricks Tool
* API Tool

Memory:

```text id="i9q6o4"
Agent = Reason + Tools + Memory
```

---

# Multimodal AI

Input Types:

* Text
* Image
* Audio
* Video

Example:

```text id="ytf6l4"
Upload dashboard screenshot
Ask why revenue dropped
```

---

# Conversational Roles

## System

Defines:

* Persona
* Rules
* Constraints
* Goals

Example:

```text id="awjgjr"
You are a Senior Data Engineer.
```

---

## User

Current task.

Example:

```text id="njdvvz"
Analyze pipeline failure.
```

---

## Assistant

Generated response.

Can also be used as examples (Few-Shot Prompting).

---

# Delimiters

## Purpose

Separate instructions, context, data, examples, and output format.

### Benefits

* Prevent prompt bleeding
* Improve clarity
* Improve reliability
* Easier maintenance

---

## Triple Backticks

Used for:

* Code
* SQL
* Logs
* JSON

Example:

```sql id="7s3z8i"
SELECT *
FROM customer;
```

---

## XML Tags

Used to label sections.

Example:

```xml id="j20wz2"
<context>
Pipeline = Customer_Load
Error = HTTP 429
</context>

<instruction>
Analyze the pipeline failure.
</instruction>
```

Why?

* Clear start/end markers
* Useful in RAG
* Useful in Agents
* Semantic meaning

---

## Markdown Headers

Example:

```markdown id="n7d58r"
### SYSTEM ###

### TASK ###

### CONTEXT ###

### OUTPUT ###
```

Why?

* Easy to read
* Easy to maintain
* Team-friendly

Memory:

```text id="sp0f7s"
Backticks = Protect Data
XML Tags = Label Meaning
Markdown Headers = Organize Sections
```

---

# Production Prompt Template

```text id="e0yjl5"
### SYSTEM ###
You are a Senior Data Engineer.

### TASK ###
Analyze pipeline failure.

### CONTEXT ###
Pipeline = Customer_Load
Error = HTTP 429

### OUTPUT ###
Root Cause:
Impact:
Fix:
```

---

# Handling Ambiguity

Rule:

```text id="xnhq3z"
Never guess.
```

## Interactive Systems

Ask clarifying questions.

Example:

```text id="8h4qei"
Which doctor?
Which day?
What time?
```

---

## Non-Interactive Systems

State assumptions.

Example:

```text id="h6b7wk"
Assumption:
Revenue growth inferred from report.
```

---

# Safety and Refusal Behavior

Define:

* What AI can do
* What AI cannot do

If unsafe:

```text id="b4f34l"
Politely refuse.
```

---

# Self-Correction

Pattern:

```text id="j1icb8"
Generate
→ Critique
→ Revise
→ Return
```

Example:

```text id="agpk9g"
Generate SQL
Check syntax
Check performance
Return final query
```

---

# Prompt Smells

## Generic Response

Cause:

```text id="nk9k1w"
Not enough context
```

---

## Format Breaker

Cause:

```text id="97uh7z"
Conflicting instructions
```

---

## Hallucinator

Cause:

```text id="s7e4dq"
Missing grounding context
```

---

## Tone Mismatch

Cause:

```text id="6yjlwm"
Weak role definition
```

---

# Troubleshooting Loop

```text id="i4cq5u"
Analyze Failure
→ Form Hypothesis
→ Change One Thing
→ Retest
```

Engineering Rule:

```text id="sk7x1t"
Change one variable at a time.
```

---

# Types of Prompts

## Zero-Shot Prompt

No examples.

---

## One-Shot Prompt

One example.

---

## Few-Shot Prompt

Multiple examples.

---

## Role Prompt

Defines identity.

---

## Instruction Prompt

Defines task.

---

## Contextual Prompt

Provides background.

---

## Structured Output Prompt

Forces output format.

---

## Chain-of-Thought Prompt

Think step-by-step.

---

## Self-Correction Prompt

Review and improve output.

---

## RAG Prompt

Use supplied documents only.

---

## Agent / Tool-Use Prompt

Use tools to solve task.

---

# Final Memory Map

```text id="0u7qyn"
Role       = Who
Objective  = What
Context    = Information
Format     = Structure

Zero-Shot  = No Example
One-Shot   = One Example
Few-Shot   = Multiple Examples

Pretraining        = Learn Language
Instruction Tuning = Follow Instructions
RLHF               = Learn Human Preferences

Context Engineering = Find Data
Prompt Engineering  = Use Data

Agent = Reason + Tools + Memory
```
