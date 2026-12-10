# Context window and memory: the one-page reference

For the makerspace assistant. Companion to [lesson 0001](../lessons/0001-context-window-and-memory.html).
Sources: Docs: Context windows; Docs: Token counting; Docs: Memory tool; Article: Effective context engineering; Wikipedia: Retrieval-augmented generation.

## The two mechanisms everything else follows from

- **Between steps:** the model keeps nothing. The weights cannot change during inference, so your program holds the transcript and re-sends the whole of it on every call. Text and cost grow at every step.
- **Between sessions:** a new session starts with an empty window. A fact survives only if it was written somewhere outside the window and its text is put back in front of the model.

## What one request carries (all of it counts)

| Part | Notes |
|---|---|
| System prompt | your role and rules |
| Tool definitions | names and arguments, written once, sent on every call |
| All messages so far | from the student and the model |
| Tool results still carried | the fastest-growing part of a loop |
| Images, documents, thinking | counted the same way |
| New output | the answer or the next tool call |

Windows run 200k to 1M tokens by model. Input longer than the window is rejected with an error; a response that reaches the limit stops early. Worked counts from the docs: a plain greeting 14 input tokens; one short question plus one small tool definition 403. Counts are estimates, and a newer tokenizer can raise them about 30 per cent.

## Three levers when the window is nearly full

| Lever | What it does | When to use it |
|---|---|---|
| Tool result clearing | drops results already used, keeping the small fact you want kept | after the assistant has acted on a big result; safe only when a tool can fetch the result again |
| Compaction | summarises the older turns and the summary takes their place, by your code or the API's server-side feature | schedule it before the limit, because your summary decides what survives |
| Files (notes) | text written outside the window: a note with the fact, or an end-of-session log read at the start of the next session | anything that must be true next week |

Prompt caching changes what you pay for text you send again, not whether those tokens count toward the window.

## The heuristic

Send the smallest set of high-signal tokens that could still answer this question. High-signal means the passage that settles it, not the chapter that contains it. Exception: a short manual read once, in one call, with no further steps, can go in whole. The rule bites when the run has several steps, because each step pays for the pile again.

## Retrieval terms

| Term | Meaning |
|---|---|
| RAG | retrieve the passages that answer the question, put them in the prompt, then generate |
| Chunk | a slice of a document, sized to be retrieved; small chunks stay focused, large ones keep an answer whole |
| Embedding | numbers for a chunk's meaning, near the numbers for similar meaning |
| Vector store | the lookup that returns the chunks nearest a query embedding |
| Retriever | the part that picks passages for your program to put in the prompt |
| Hybrid search | embeddings plus ordinary keyword matching, so a query worded one way reaches a page worded another |
| Just-in-time retrieval | search or open a file at the moment you need it, instead of loading everything up front |

Two limits to design around: nearest in number space is not correct, so keep a keyword fallback; a chunk boundary can split a procedure in half, so check the answer is inside one chunk.

## The four decisions to write down for any request

1. **In the window at each step:** system prompt, the tool definitions this request can use, the student's message, each tool request and result as it happens, and only the retrieved pages.
2. **What to clear:** the big results once used, replaced by a one-line note; compaction if the run goes long.
3. **What goes to a file:** the facts next week will need, with a date; one line in an end-of-session log.
4. **How documents are searched:** a query built from the question, 2 or 3 passages returned by hybrid search, never the whole manual.

## Misconceptions to watch for

- **M7** history is already paid for, so only today's message costs. It is re-sent and re-paid on every call.
- **M8** a bigger window means better recall. It buys room, not accuracy; a fuller window makes one fact harder to attend to.
- **M9** the model remembers the conversation like a person, and learned from it. The window starts empty and the weights do not change.
- **M10** memory means keeping everything in the window. Keeping everything is a choice, and clearing is a control you have.
- Already open from earlier quizzes: **M1** a longer prompt makes an agent, **M3** automatic memory of past conversations defines an agent, **M4** the model runs the tools, **M6** no stopping condition is needed.
