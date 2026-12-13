# Interview Q&A bank

How to use it:
- Every night in the 01:15 breadth block, answer that day's questions in **your own words** (≤ 5 sentences, one example).
- Answer from the day's resources and your own code. Use Claude only to check an answer *after* you've written it.
- Add any question an interviewer, a recruiter or a post asks you that isn't here.
- Quiz yourself: `python3 scripts/quiz.py 15` asks random questions you've already unlocked, weakest first.

Format: keep each question on a `### [Day N] ...` line; write the answer under it.

## Explain it (from each day)

### [Day 1] What does clean_phone(' +44 (0)20 7946-0958 ') return, step by step?

_Answer:_ 

### [Day 1] Why does each function return a value instead of printing it?

_Answer:_ 

### [Day 2] Why wrap each row in try/except instead of the whole loop?

_Answer:_ 

### [Day 2] How do you find duplicate emails with a dict or a set?

_Answer:_ 

### [Day 3] What does Pydantic do that your own if-checks didn't?

_Answer:_ 

### [Day 3] Walk through what happens from `git checkout -b` to a merged pull request.

_Answer:_ 

### [Day 4] What do 401, 404, 429 and 500 mean, and which ones should you retry?

_Answer:_ 

### [Day 4] How does cursor pagination work, and what breaks if you ignore it?

_Answer:_ 

### [Day 5] Why ask for a schema instead of parsing free text?

_Answer:_ 

### [Day 5] What happens in your code when Gemini returns 429?

_Answer:_ 

### [Day 5] What does one RFQ cost, and how did you calculate it?

_Answer:_ 

### [Day 6] When is a fixed workflow better than an agent?

_Answer:_ 

### [Day 6] What makes a tool description good or bad for the model?

_Answer:_ 

### [Day 6] Why does the agent need a step budget?

_Answer:_ 

### [Day 7] What are the customer's success criteria, in their words?

_Answer:_ 

### [Day 8] Why are query parameters safe and f-strings not?

_Answer:_ 

### [Day 8] Write the SQL for 'top 5 requested parts this week' out loud.

_Answer:_ 

### [Day 9] Why fake the LLM in unit tests?

_Answer:_ 

### [Day 9] Walk through your RCA: symptom, root cause, fix, prevention.

_Answer:_ 

### [Day 10] What happens between `curl` and your function running?

_Answer:_ 

### [Day 10] Why do secrets go in environment variables, not the image?

_Answer:_ 

### [Day 11] Why check the judge against your own labels?

_Answer:_ 

### [Day 11] What's the difference between p50 and p95, and which one does the customer feel?

_Answer:_ 

### [Day 12] What makes an open-source PR easy for a maintainer to merge?

_Answer:_ 

### [Day 13] Why can't a better prompt alone stop prompt injection?

_Answer:_ 

### [Day 13] Which guardrail stops the 90%-off attack, and where does it live?

_Answer:_ 

### [Day 14] What's your one-sentence answer to 'What if it's wrong?'

_Answer:_ 

### [Day 15] What is an embedding, in one sentence a buyer would understand?

_Answer:_ 

### [Day 15] How did you choose chunk size?

_Answer:_ 

### [Day 16] Why does vector search confuse M8 and M6?

_Answer:_ 

### [Day 16] What does a reranker do that the first search can't?

_Answer:_ 

### [Day 17] When is a multi-agent design worse than one agent?

_Answer:_ 

### [Day 17] What does a checkpoint let you do after a crash?

_Answer:_ 

### [Day 18] Why does a Lambda get an IAM role instead of access keys?

_Answer:_ 

### [Day 19] What's one SLO for this API, and what happens when you break it?

_Answer:_ 

### [Day 20] Where does state live in your page, and what triggers a re-render?

_Answer:_ 

### [Day 20] Why does the API URL go in an environment variable?

_Answer:_ 

### [Day 21] Walk through your postmortem: impact, root cause, fix, prevention.

_Answer:_ 

### [Day 21] Which test did you fail, and what's your plan to fix it in the next 2 weeks?

_Answer:_ 

### [Day 22] What can your Lambda's role do, and what can it not do?

_Answer:_ 

### [Day 22] Tell the whole project story in 2 minutes.

_Answer:_ 

## Breadth: How LLMs work

### [Day 1] What is a token, and why do API prices and limits use tokens instead of words?

_Answer:_ 

### [Day 1] What is a context window, and what happens when your prompt is longer than it?

_Answer:_ 

### [Day 1] What does temperature change? When would you set it to 0?

_Answer:_ 

### [Day 1] Why does an LLM sometimes state wrong facts confidently (hallucinate)?

_Answer:_ 

### [Day 1] What is the difference between a base model and an instruction-tuned (chat) model?

_Answer:_ 

## Breadth: Prompting vs RAG vs fine-tuning

### [Day 2] A customer wants the bot to answer from their 500 product manuals. Prompting, RAG or fine-tuning, and why?

_Answer:_ 

### [Day 2] When is fine-tuning the right answer?

_Answer:_ 

### [Day 2] What problems does RAG not solve?

_Answer:_ 

### [Day 2] What is few-shot prompting, and when does it help?

_Answer:_ 

### [Day 2] How would you decide, with data, whether a change to the prompt made things better?

_Answer:_ 

## Breadth: Choosing a model

### [Day 3] How do you pick a model for a new feature? Name the 4 things you compare.

_Answer:_ 

### [Day 3] When would you choose a small, cheap model over the best one?

_Answer:_ 

### [Day 3] What are the trade-offs of open-weight models (e.g. Llama) versus closed APIs?

_Answer:_ 

### [Day 3] What is model routing, and why do teams do it?

_Answer:_ 

### [Day 3] A model provider has an outage during a customer demo. What should your system do?

_Answer:_ 

## Breadth: Embedding models and vector databases

### [Day 4] What is an embedding, explained to a non-technical buyer?

_Answer:_ 

### [Day 4] Why is cosine similarity used to compare embeddings?

_Answer:_ 

### [Day 4] What does a vector index (e.g. HNSW) trade away to be fast?

_Answer:_ 

### [Day 4] When would you use pgvector instead of a dedicated vector database?

_Answer:_ 

### [Day 4] Why can't you mix embeddings from two different models in one index?

_Answer:_ 

## Breadth: Authentication

### [Day 5] What is the difference between authentication and authorisation?

_Answer:_ 

### [Day 5] How does an API key work, and where should it never appear?

_Answer:_ 

### [Day 5] Explain the OAuth flow when an app asks to read someone's Google Drive.

_Answer:_ 

### [Day 5] What is a JWT, and what's inside one?

_Answer:_ 

### [Day 5] A customer's API key leaked on GitHub. What do you do, in order?

_Answer:_ 

## Breadth: REST, GraphQL, gRPC and webhooks

### [Day 6] What makes an API RESTful? Give an example of a good resource URL.

_Answer:_ 

### [Day 6] When would a team pick GraphQL over REST?

_Answer:_ 

### [Day 6] Why is gRPC popular for service-to-service calls?

_Answer:_ 

### [Day 6] What is a webhook, and how is it different from polling?

_Answer:_ 

### [Day 6] How do you make a webhook receiver safe against fake or repeated calls?

_Answer:_ 

## Breadth: SQL vs NoSQL

### [Day 8] When would you choose Postgres over MongoDB, and the other way round?

_Answer:_ 

### [Day 8] What is an index, and what does it cost you?

_Answer:_ 

### [Day 8] What is a transaction, and what does ACID stand for?

_Answer:_ 

### [Day 8] What is SQL injection, and how do query parameters prevent it?

_Answer:_ 

### [Day 8] What does a JOIN do? Explain an INNER JOIN with two tables.

_Answer:_ 

## Breadth: Caching, queues and background jobs

### [Day 9] What would you cache in an LLM application, and what's the risk?

_Answer:_ 

### [Day 9] What is cache invalidation, and why is it hard?

_Answer:_ 

### [Day 9] Why would you put work on a queue instead of doing it inside the API request?

_Answer:_ 

### [Day 9] What does 'at-least-once delivery' mean for your job code?

_Answer:_ 

### [Day 9] What is idempotency, and why does it matter for retries?

_Answer:_ 

## Breadth: Scaling

### [Day 10] What is the difference between vertical and horizontal scaling?

_Answer:_ 

### [Day 10] What does a load balancer do?

_Answer:_ 

### [Day 10] Why do stateless services scale more easily?

_Answer:_ 

### [Day 10] Your API gets 10× more traffic tomorrow. What breaks first, and what do you do?

_Answer:_ 

### [Day 10] What is rate limiting, and where would you put it?

_Answer:_ 

## Breadth: Observability

### [Day 11] What's the difference between logs, metrics and traces?

_Answer:_ 

### [Day 11] What would you log for every LLM call?

_Answer:_ 

### [Day 11] What is p95 latency, and why not just use the average?

_Answer:_ 

### [Day 11] What is an SLO, and what happens when you miss it?

_Answer:_ 

### [Day 11] A customer says 'the bot is slow today'. How do you investigate?

_Answer:_ 

## Breadth: CI/CD and deploys

### [Day 13] What does CI run on every pull request in your project, and why?

_Answer:_ 

### [Day 13] What is the difference between continuous delivery and continuous deployment?

_Answer:_ 

### [Day 13] What is a blue-green deploy?

_Answer:_ 

### [Day 13] What is a canary release?

_Answer:_ 

### [Day 13] A deploy broke production. What do you do in the first 10 minutes?

_Answer:_ 

## Breadth: Kubernetes

### [Day 15] What problem does Kubernetes solve?

_Answer:_ 

### [Day 15] What is a pod, and how is it different from a container?

_Answer:_ 

### [Day 15] When is Kubernetes overkill for a team?

_Answer:_ 

### [Day 15] What is the difference between a Docker image and a container?

_Answer:_ 

### [Day 15] How would you explain Docker to a customer's IT manager?

_Answer:_ 

## Breadth: GPUs and inference

### [Day 16] Why do LLMs run on GPUs instead of CPUs?

_Answer:_ 

### [Day 16] What is the difference between training and inference?

_Answer:_ 

### [Day 16] What makes one model call slower than another (name 3 things)?

_Answer:_ 

### [Day 16] What is streaming, and why does it make an app feel faster?

_Answer:_ 

### [Day 16] What is quantisation, and what's the trade-off?

_Answer:_ 

## Breadth: Voice agents

### [Day 17] Describe the pipeline of a voice agent from the caller speaking to hearing the reply.

_Answer:_ 

### [Day 17] Why is latency harder for voice agents than for chat?

_Answer:_ 

### [Day 17] What happens when the caller interrupts the agent mid-sentence?

_Answer:_ 

### [Day 17] How would you test a voice agent before it goes live?

_Answer:_ 

### [Day 17] What compliance issues come with recording calls?

_Answer:_ 

## Breadth: Big-O and data structures

### [Day 20] What does O(n) mean, in plain words?

_Answer:_ 

### [Day 20] Why is checking 'x in a_set' faster than 'x in a_list'?

_Answer:_ 

### [Day 20] When would you use a dict instead of a list?

_Answer:_ 

### [Day 20] What is a stack, and where does one appear in real code?

_Answer:_ 

### [Day 20] Your script is slow on 1 million rows. How do you find out why?

_Answer:_ 

## Your projects

### [Day 8] Walk me through the migration helper: what goes in, what comes out, and how bad rows are handled.

_Answer:_ 

### [Day 10] Walk me through the RFQ agent in 2 minutes: problem, approach, result.

_Answer:_ 

### [Day 10] Why did you deploy on Render instead of AWS for the API?

_Answer:_ 

### [Day 11] How do you know the agent is good enough to go live? What are the numbers?

_Answer:_ 

### [Day 13] What stops a customer email from making the agent give a 90% discount?

_Answer:_ 

### [Day 15] Tell me about your open-source PR: the bug, how you found the cause, and the fix.

_Answer:_ 

### [Day 16] Why hybrid search instead of only vector search for part numbers?

_Answer:_ 

### [Day 17] Why did you split the agent into a supervisor and specialists, and what got worse?

_Answer:_ 

### [Day 20] Why is there a human approval step, and who sees what?

_Answer:_ 

### [Day 22] What would you change first if this had to handle 10,000 RFQs a day?

_Answer:_ 

## Customer-facing and behavioural

### [Day 1] Why do you want to be a Forward Deployed Engineer, coming from sales?

_Answer:_ 

### [Day 3] Tell me about a time you had to learn something technical very fast.

_Answer:_ 

### [Day 7] What do you ask in the first 10 minutes of a discovery call?

_Answer:_ 

### [Day 7] How do you turn 'we want AI' into measurable success criteria?

_Answer:_ 

### [Day 14] The customer says 'your demo is cool but how do I know it won't make mistakes?' Answer them.

_Answer:_ 

### [Day 14] A VP asks what the pilot will cost per month. How do you answer when you're not sure?

_Answer:_ 

### [Day 14] How do you explain an LLM's limits to a buyer without scaring them off?

_Answer:_ 

### [Day 21] Tell me about a time something you built failed in front of someone. What did you do?

_Answer:_ 

### [Day 21] A customer asks for a big new feature by Friday. How do you respond?

_Answer:_ 

### [Day 21] How do you write an incident update to a customer while you don't yet know the cause?

_Answer:_ 
