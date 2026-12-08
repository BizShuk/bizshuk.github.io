---
topic: 3.rag-and-retrieval
question_count: 28
source_commit: 14c0106e2794bd4d355e6a9145b375a19b912bac
source_synced_at: 2026-09-20
---

# RAG and Retrieval

| Question | Asked at |
| --- | --- |
| [Design permission-aware retrieval: users must never see content they can't access in the source system.](permission-aware-retrieval-users-must-never-a1b7e8.md) | microsoft, databricks, glean, palantir |
| [How do you attribute every claim in a generated answer to a specific retrieved span?](attribute-every-claim-generated-answer-specific-50b9ed.md) | perplexity, harvey, abridge |
| [How do you choose between a sparse retriever (BM25) and a dense retriever? When do you need both?](choose-sparse-retriever-bm25-dense-retriever-e949cb.md) | microsoft, perplexity, glean |
| [What is a reranker, when should you use one, and what does a cross-encoder cost you?](reranker-use-one-cross-encoder-cost-70cd21.md) | cohere, microsoft, perplexity |
| [How do you keep an index fresh when the underlying corpus changes continuously?](keep-index-fresh-underlying-corpus-changes-8e78ff.md) | perplexity, cursor |
| [The agent answers from a customer's knowledge base, which contains outdated and contradictory articles. How do you prevent confidently wrong answers?](agent-answers-from-customer-knowledge-base-b7eaa4.md) | sierra |
| [What causes semantic drift in embedding search and how do you detect it?](causes-semantic-drift-embedding-search-detect-a4dfea.md) | cohere |
| [How would you chunk and embed heterogeneous enterprise content: Slack threads, Jira tickets, Google Docs, PDFs?](chunk-embed-heterogeneous-enterprise-content-slack-9a4c42.md) | glean |
| [What chunking strategy would you use for a large technical documentation corpus, and why?](chunking-strategy-use-large-technical-documentation-a2bb8e.md) | glean |
| [Design cross-lingual RAG: the knowledge base is in English and Hindi, but users ask in Tamil, Telugu or transliterated Hinglish.](cross-lingual-rag-knowledge-base-english-366b74.md) | sarvam |
| [A customer 10x'd their indexed documents and reports answer quality “got noticeably worse.” Drive the investigation.](customer-10x-their-indexed-documents-reports-e3bdd7.md) | cohere |
| [Discuss reranker architecture choices: cross-encoder, ColBERT, LLM-based.](discuss-reranker-architecture-choices-cross-encoder-d709fa.md) | perplexity |
| [An enterprise wants semantic search over ~100M documents but is balking at vector-index cost. Walk me through embedding compression options and the maths.](enterprise-wants-semantic-search-over-100m-35234d.md) | cohere |
| [How would you evaluate multilingual retrieval quality when employees query in French and Korean over mostly-English documents?](evaluate-multilingual-retrieval-quality-employees-query-94e02b.md) | cohere |
| [How would you evaluate the quality of a RAG pipeline: retrieval and generation separately?](evaluate-quality-rag-pipeline-retrieval-generation-a1b601.md) | cohere |
| [You have an embedding model and a reranker. Why sell both? Design the two-stage retrieval pipeline and tell me when the reranker earns its latency.](have-embedding-model-reranker-sell-both-eb6433.md) | cohere |
| [A lawyer asks about a 200-page credit agreement where the operative clause on page 140 depends on a defined term on page 8. How do you build retrieval that gets this right?](lawyer-asks-200-page-credit-agreement-59a370.md) | harvey |
| [For a long-context assistant, when is a 1M-token context window the right tool, and when should you use retrieval instead?](long-context-assistant-1m-token-context-7f6fe2.md) | moonshot-kimi |
| [Long context windows keep getting cheaper. Why not drop retrieval and stuff the whole repo into context for every request?](long-context-windows-keep-getting-cheaper-afee84.md) | cursor |
| [The patient's chart already lists their medications. How would you use that to improve transcription of drug names, and how would you keep it from backfiring?](patient-chart-already-lists-their-medications-64343f.md) | abridge |
| [When would you put a whole contract in the context window instead of retrieving over it? Defend the answer with numbers.](put-whole-contract-context-window-instead-86e1d1.md) | harvey |
| [Why is RAG the right architecture for an enterprise assistant instead of fine-tuning on the company's data? Where does RAG break?](rag-right-architecture-enterprise-assistant-instead-506246.md) | glean |
| [You retrieved 50 candidate passages but the model's useful context budget is ~10. How do you choose, and how do you know your choices are good?](retrieved-50-candidate-passages-but-model-6ddce1.md) | perplexity |
| [Users ask “how many open orders are blocked on a supplier issue?” Plain RAG gets this wrong. Why, and what's the right architecture?](users-ask-many-open-orders-blocked-b2517b.md) | palantir |
| [How does agentic RAG differ from standard RAG, and when is the extra complexity justified?](agentic-rag-differ-from-standard-rag-cef924.md) | — |
| [How do you handle tables, figures and multi-column PDFs in a retrieval pipeline?](handle-tables-figures-multi-column-pdfs-fc2283.md) | — |
| [Compare HNSW, IVF-PQ and flat indexes. How do you pick, and what does recall@k cost in latency?](hnsw-ivf-pq-flat-indexes-pick-dc0fcb.md) | — |
| [What is HyDE (hypothetical document embeddings) and when does it outperform standard dense retrieval?](hyde-hypothetical-document-embeddings-outperform-standard-bf9ead.md) | — |
