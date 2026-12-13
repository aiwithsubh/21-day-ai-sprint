"""Create docs/qa-bank.md: the interview question bank for the sprint.

Run once: python3 scripts/make_qa_bank.py
It refuses to overwrite an existing bank (your answers live in it). Use --force to rebuild.

Questions come from four places:
  1. every day's "Explain it" questions (data/curriculum.json)
  2. 5 questions per nightly breadth topic (BREADTH_QUESTIONS below)
  3. project walkthrough questions
  4. customer-facing and behavioural questions FDE interviews ask about
Each question is tagged with the day it becomes fair game, so the quiz never asks
about something you haven't learned yet.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

BREADTH_QUESTIONS = {
    "How LLMs work": [
        "What is a token, and why do API prices and limits use tokens instead of words?",
        "What is a context window, and what happens when your prompt is longer than it?",
        "What does temperature change? When would you set it to 0?",
        "Why does an LLM sometimes state wrong facts confidently (hallucinate)?",
        "What is the difference between a base model and an instruction-tuned (chat) model?",
    ],
    "Prompting vs RAG vs fine-tuning": [
        "A customer wants the bot to answer from their 500 product manuals. Prompting, RAG or fine-tuning, and why?",
        "When is fine-tuning the right answer?",
        "What problems does RAG not solve?",
        "What is few-shot prompting, and when does it help?",
        "How would you decide, with data, whether a change to the prompt made things better?",
    ],
    "Choosing a model": [
        "How do you pick a model for a new feature? Name the 4 things you compare.",
        "When would you choose a small, cheap model over the best one?",
        "What are the trade-offs of open-weight models (e.g. Llama) versus closed APIs?",
        "What is model routing, and why do teams do it?",
        "A model provider has an outage during a customer demo. What should your system do?",
    ],
    "Embedding models and vector databases": [
        "What is an embedding, explained to a non-technical buyer?",
        "Why is cosine similarity used to compare embeddings?",
        "What does a vector index (e.g. HNSW) trade away to be fast?",
        "When would you use pgvector instead of a dedicated vector database?",
        "Why can't you mix embeddings from two different models in one index?",
    ],
    "Authentication": [
        "What is the difference between authentication and authorisation?",
        "How does an API key work, and where should it never appear?",
        "Explain the OAuth flow when an app asks to read someone's Google Drive.",
        "What is a JWT, and what's inside one?",
        "A customer's API key leaked on GitHub. What do you do, in order?",
    ],
    "REST, GraphQL, gRPC and webhooks": [
        "What makes an API RESTful? Give an example of a good resource URL.",
        "When would a team pick GraphQL over REST?",
        "Why is gRPC popular for service-to-service calls?",
        "What is a webhook, and how is it different from polling?",
        "How do you make a webhook receiver safe against fake or repeated calls?",
    ],
    "SQL vs NoSQL": [
        "When would you choose Postgres over MongoDB, and the other way round?",
        "What is an index, and what does it cost you?",
        "What is a transaction, and what does ACID stand for?",
        "What is SQL injection, and how do query parameters prevent it?",
        "What does a JOIN do? Explain an INNER JOIN with two tables.",
    ],
    "Caching, queues and background jobs": [
        "What would you cache in an LLM application, and what's the risk?",
        "What is cache invalidation, and why is it hard?",
        "Why would you put work on a queue instead of doing it inside the API request?",
        "What does 'at-least-once delivery' mean for your job code?",
        "What is idempotency, and why does it matter for retries?",
    ],
    "Scaling": [
        "What is the difference between vertical and horizontal scaling?",
        "What does a load balancer do?",
        "Why do stateless services scale more easily?",
        "Your API gets 10× more traffic tomorrow. What breaks first, and what do you do?",
        "What is rate limiting, and where would you put it?",
    ],
    "Observability": [
        "What's the difference between logs, metrics and traces?",
        "What would you log for every LLM call?",
        "What is p95 latency, and why not just use the average?",
        "What is an SLO, and what happens when you miss it?",
        "A customer says 'the bot is slow today'. How do you investigate?",
    ],
    "CI/CD and deploys": [
        "What does CI run on every pull request in your project, and why?",
        "What is the difference between continuous delivery and continuous deployment?",
        "What is a blue-green deploy?",
        "What is a canary release?",
        "A deploy broke production. What do you do in the first 10 minutes?",
    ],
    "Kubernetes": [
        "What problem does Kubernetes solve?",
        "What is a pod, and how is it different from a container?",
        "When is Kubernetes overkill for a team?",
        "What is the difference between a Docker image and a container?",
        "How would you explain Docker to a customer's IT manager?",
    ],
    "GPUs and inference": [
        "Why do LLMs run on GPUs instead of CPUs?",
        "What is the difference between training and inference?",
        "What makes one model call slower than another (name 3 things)?",
        "What is streaming, and why does it make an app feel faster?",
        "What is quantisation, and what's the trade-off?",
    ],
    "Voice agents": [
        "Describe the pipeline of a voice agent from the caller speaking to hearing the reply.",
        "Why is latency harder for voice agents than for chat?",
        "What happens when the caller interrupts the agent mid-sentence?",
        "How would you test a voice agent before it goes live?",
        "What compliance issues come with recording calls?",
    ],
    "Big-O and data structures": [
        "What does O(n) mean, in plain words?",
        "Why is checking 'x in a_set' faster than 'x in a_list'?",
        "When would you use a dict instead of a list?",
        "What is a stack, and where does one appear in real code?",
        "Your script is slow on 1 million rows. How do you find out why?",
    ],
}

PROJECT_QUESTIONS = [
    (10, "Walk me through the RFQ agent in 2 minutes: problem, approach, result."),
    (10, "Why did you deploy on Render instead of AWS for the API?"),
    (11, "How do you know the agent is good enough to go live? What are the numbers?"),
    (13, "What stops a customer email from making the agent give a 90% discount?"),
    (16, "Why hybrid search instead of only vector search for part numbers?"),
    (17, "Why did you split the agent into a supervisor and specialists, and what got worse?"),
    (20, "Why is there a human approval step, and who sees what?"),
    (22, "What would you change first if this had to handle 10,000 RFQs a day?"),
    (8, "Walk me through the migration helper: what goes in, what comes out, and how bad rows are handled."),
    (15, "Tell me about your open-source PR: the bug, how you found the cause, and the fix."),
]

CUSTOMER_QUESTIONS = [
    (7, "What do you ask in the first 10 minutes of a discovery call?"),
    (7, "How do you turn 'we want AI' into measurable success criteria?"),
    (14, "The customer says 'your demo is cool but how do I know it won't make mistakes?' Answer them."),
    (14, "A VP asks what the pilot will cost per month. How do you answer when you're not sure?"),
    (14, "How do you explain an LLM's limits to a buyer without scaring them off?"),
    (21, "Tell me about a time something you built failed in front of someone. What did you do?"),
    (21, "A customer asks for a big new feature by Friday. How do you respond?"),
    (21, "How do you write an incident update to a customer while you don't yet know the cause?"),
    (1, "Why do you want to be a Forward Deployed Engineer, coming from sales?"),
    (3, "Tell me about a time you had to learn something technical very fast."),
]


def main():
    out = ROOT / "docs" / "qa-bank.md"
    if out.exists() and "--force" not in sys.argv:
        print(f"{out} already exists (it holds your answers). Use --force to rebuild it from scratch.")
        return

    days = json.loads((ROOT / "data" / "curriculum.json").read_text())["days"]
    entries = []  # (day, section, question)
    for d in days:
        for q in d.get("explain", []):
            entries.append((d["day"], "Explain it (from each day)", q))
        if d.get("breadth"):
            first_word = lambda text: text.lower().split()[0].strip(",;:")
            topic = next((t for t in BREADTH_QUESTIONS if first_word(d["breadth"]) == first_word(t)), None)
            for q in BREADTH_QUESTIONS.get(topic, []):
                entries.append((d["day"], f"Breadth: {topic}", q))
    entries += [(day, "Your projects", q) for day, q in PROJECT_QUESTIONS]
    entries += [(day, "Customer-facing and behavioural", q) for day, q in CUSTOMER_QUESTIONS]

    lines = [
        "# Interview Q&A bank",
        "",
        "How to use it:",
        "- Every night in the 01:15 breadth block, answer that day's questions in **your own words** (≤ 5 sentences, one example).",
        "- Answer from the day's resources and your own code. Use Claude only to check an answer *after* you've written it.",
        "- Add any question an interviewer, a recruiter or a post asks you that isn't here.",
        "- Quiz yourself: `python3 scripts/quiz.py 15` asks random questions you've already unlocked, weakest first.",
        "",
        "Format: keep each question on a `### [Day N] ...` line; write the answer under it.",
        "",
    ]
    order = ["Explain it (from each day)"] + [f"Breadth: {t}" for t in BREADTH_QUESTIONS] + ["Your projects", "Customer-facing and behavioural"]
    for section in [s for s in order if any(e[1] == s for e in entries)]:
        lines += [f"## {section}", ""]
        for day, s, q in sorted((e for e in entries if e[1] == section), key=lambda e: e[0]):
            lines += [f"### [Day {day}] {q}", "", "_Answer:_ ", ""]
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"{len(entries)} questions written to {out}")


if __name__ == "__main__":
    main()
