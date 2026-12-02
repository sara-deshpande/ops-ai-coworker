# Ops AI Coworker

An internal AI assistant for operations teams that answers business questions by combining live database numbers with cited company policy, and drafts follow-up actions for human approval.

**Status:** in progress (week 1 of 11)

## What it will do

- **Text-to-SQL:** turns plain-English questions into safe SQL over the operations database
- **Hybrid RAG:** searches policy documents by meaning and keyword, and cites the exact section used
- **Combined answers:** shows the numbers, the SQL it ran, and the policy sources together
- **Human approval:** drafts actions such as supplier warning emails that wait in a queue until a person approves, edits, or rejects them

All features above are planned.

## Demo data

Runs on the public Olist Brazilian e-commerce dataset (about 100k orders), framed as a fictional marketplace called Larkspur Goods. Retail is only the demo domain. Company-specific settings live in `domains/`, so the core code works for other businesses.

## Tech stack

Python, uv, PostgreSQL with pgvector, Docker

## Architecture

Coming soon.

## Setup

Coming soon.

## Results

Coming soon.