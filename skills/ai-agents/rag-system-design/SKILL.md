---
name: rag-system-design
description: "Design retrieval-augmented generation over documents with chunking, hybrid search, citations, and evaluation. Use this skill before answering whenever someone wants a bot that answers from their documents, or says it gives wrong answers from them."
license: MIT
---

# RAG System Design

## Purpose

Answers grounded in retrievable sources.

**Objectives**

- Retrieve the right passages
- Cite them
- Admit when the answer is absent

## When to use

- Document Q&A, support bots, internal search

## Instructions and workflow

1. Profile the corpus: formats, size, update rate, permissions
2. Check whether it fits in context without retrieval
3. Chunk along document structure and keep titles and metadata
4. Combine keyword and vector search; add reranking if needed
5. Enforce user permissions at retrieval time
6. Instruct the model to answer from passages and cite them
7. Measure retrieval recall and answer faithfulness separately

## Best practices

- Re-index on change and delete removed documents

## Example

Wrong answers about pricing: retrieval returned last year's sheet. Add effective-date metadata and filter on it.

## Output format

Pipeline diagram, chunking and retrieval settings, eval questions with expected sources.

## Common mistakes

- Blaming the model when retrieval failed
- Ignoring access control

## Limitations

- Poor source documents produce poor answers
