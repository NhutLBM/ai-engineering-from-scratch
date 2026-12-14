# My AI Engineering Path
<!-- Managed by the ai-engineering-from-scratch learning skills.
     Repo: https://github.com/rohitg00/ai-engineering-from-scratch -->

## Mission
Career change into AI engineering. Build goal: a RAG product (retrieval-augmented generation over my own data).

## Placement
- Date: 2026-12-11
- Score: 2/10 (Math & Statistics 0/2, Classical ML 0/2, Deep Learning 0/2, NLP & Transformers 1/2, Applied AI 1/2)
- Entry point: Phase 1: Math Foundations
- Pace: ~2 h/week
- Teaching language: Vietnamese
- Teaching style: hands-on. Little hand arithmetic; have the learner run code, change numbers, and say what changed (chosen 2026-12-13). Warm-up: one short question only (since 2026-12-14, longer ones were often skipped)

## Path
| Phase | Name | Status | Est. hours |
|-------|------|--------|------------|
| 0 | Setup & Tooling | Skip | -- |
| 1 | Math Foundations | Done | -- |
| 2 | ML Fundamentals | Done | -- |
| 3 | Deep Learning Core | Done | -- |
| 4 | Computer Vision | Skip | -- |
| 5 | NLP — Foundations to Advanced | Done | -- |
| 6 | Speech & Audio | Skip | -- |
| 7 | Transformers Deep Dive | Done | -- |
| 8 | Generative AI | Skip | -- |
| 9 | Reinforcement Learning | Skip | -- |
| 10 | LLMs from Scratch | Skip | -- |
| 11 | LLM Engineering | Do | 13.5 |
| 12 | Multimodal AI | Skip | -- |
| 13 | Tools & Protocols | Skip | -- |
| 14 | Agent Engineering | Skip | -- |
| 15 | Autonomous Systems | Skip | -- |
| 16 | Multi-Agent & Swarms | Skip | -- |
| 17 | Infrastructure & Production | Skip | -- |
| 18 | Ethics, Safety & Alignment | Do | 1.25 |
| 19 | Capstone Projects | Do | 9 |
| | **Total remaining (Review + Do)** | | **23.75** |

## Route
Short RAG-focused route, chosen 2026-12-13 to replace the full 1154 h plan.
For the tutor: in a `Do` phase, teach only the lessons listed here, in this order. The next lesson is the first unchecked one. Tick it when it is logged. Set a phase to `Done` when all its listed lessons are ticked. Where a lesson names a prerequisite that is not on this route, explain the needed idea briefly instead of sending the learner back.

- [x] 01-math-foundations/01-linear-algebra-intuition (60 min)
- [x] 01-math-foundations/02-vectors-matrices-operations (60 min)
- [x] 01-math-foundations/03-matrix-transformations (75 min)
- [x] 01-math-foundations/04-calculus-for-ml (60 min)
- [x] 01-math-foundations/06-probability-and-distributions (75 min)
- [x] 01-math-foundations/14-norms-and-distances (90 min)
- [x] 02-ml-fundamentals/01-what-is-machine-learning (45 min)
- [x] 02-ml-fundamentals/09-model-evaluation (90 min)
- [x] 03-deep-learning-core/01-the-perceptron (60 min)
- [x] 03-deep-learning-core/02-multi-layer-networks (90 min)
- [x] 05-nlp-foundations-to-advanced/01-text-processing (45 min)
- [x] 05-nlp-foundations-to-advanced/02-bag-of-words-tfidf (75 min)
- [x] 05-nlp-foundations-to-advanced/03-word-embeddings-word2vec (75 min)
- [x] 05-nlp-foundations-to-advanced/10-attention-mechanism (45 min)
- [x] 05-nlp-foundations-to-advanced/14-information-retrieval-search (75 min)
- [x] 05-nlp-foundations-to-advanced/19-subword-tokenization (60 min)
- [x] 05-nlp-foundations-to-advanced/22-embedding-models-deep-dive (60 min)
- [x] 05-nlp-foundations-to-advanced/23-chunking-strategies-rag (60 min)
- [x] 05-nlp-foundations-to-advanced/27-llm-evaluation-frameworks (75 min)
- [x] 07-transformers-deep-dive/02-self-attention-from-scratch (90 min)
- [x] 07-transformers-deep-dive/03-multi-head-attention (75 min)
- [x] 07-transformers-deep-dive/05-full-transformer (75 min)
- [x] 11-llm-engineering/01-prompt-engineering (90 min)
- [ ] 11-llm-engineering/02-few-shot-cot (45 min)
- [ ] 11-llm-engineering/03-structured-outputs (90 min)
- [ ] 11-llm-engineering/04-embeddings (75 min)
- [ ] 11-llm-engineering/05-context-engineering (90 min)
- [ ] 11-llm-engineering/06-rag (90 min)
- [ ] 11-llm-engineering/07-advanced-rag (90 min)
- [ ] 11-llm-engineering/09-function-calling (75 min)
- [ ] 11-llm-engineering/10-evaluation (45 min)
- [ ] 11-llm-engineering/11-caching-cost (45 min)
- [ ] 11-llm-engineering/12-guardrails (45 min)
- [ ] 11-llm-engineering/13-production-app (120 min)
- [ ] 18-ethics-safety-alignment/15-indirect-prompt-injection (75 min)
- [ ] 19-capstone-projects/64-chunking-strategies-advanced (90 min)
- [ ] 19-capstone-projects/65-hybrid-retrieval-bm25-dense (90 min)
- [ ] 19-capstone-projects/66-reranker-cross-encoder (90 min)
- [ ] 19-capstone-projects/67-query-rewriting-hyde (90 min)
- [ ] 19-capstone-projects/68-rag-eval-precision-recall (90 min)
- [ ] 19-capstone-projects/69-end-to-end-rag-system (90 min)

Optional, after the route: 01-math-foundations/05-chain-rule-and-autodiff and 03-deep-learning-core/03-backpropagation (how models learn), 11-llm-engineering/08-fine-tuning-lora, 19-capstone-projects/08-production-rag-chatbot (30 h project).

## Progress log
| Date | Lesson | Quiz | Note |
|------|--------|------|------|
| 2026-12-11 | 01-math-foundations/01-linear-algebra-intuition | 1/3 | Dot product solid (32). Matrix @ vector: multiplies pairs right but kept skipping the final "add into one number" step; said 6 outputs for a 2x3 layer. Said rank 3 for a set with one dependent vector. Switched to Vietnamese mid-lesson. |
| 2026-12-13 | 01-math-foundations/02-vectors-matrices-operations | 2/2 | Taught in Vietnamese. Warm-up 2/2 (rank, LoRA). Matrix @ vector now solid, including the final sum; ran a full relu(W @ x + b) layer by hand correctly. Broadcasting and det = 0 fine. Asked me to work the 2x2 @ 2x2 example and the docs @ q shape question, so recheck matrix @ matrix in the next warm-up. |
| 2026-12-13 | 01-math-foundations/03-matrix-transformations | 1/3 | Warm-up 2/2, did 2x2 @ 2x2 alone. Got every worked check right (reading columns, kept order scale-then-rotate, eigenvalue 1 for [1,-1], 0.5^3 = 1/8), but asked me to solve the reflection one. Quiz misses were on the wording, not the arithmetic: blamed addition for R @ S != S @ R, and said eigenvalues > 1 converge to 1. |
| 2026-12-13 | 01-math-foundations/04-calculus-for-ml | 3/3 | Warm-up 1/2: eigenvalue size now correct, but said matrix addition also depends on order. Gradient descent steps with positive derivatives done alone (1D and 2D). Asked me to solve both negative-derivative questions (slope of x^2 at -2; dw = -24 so w goes up), so recheck sign handling in the next warm-up. |
| 2026-12-13 | 01-math-foundations/06-probability-and-distributions | 3/3 | Warm-up not attempted (negative derivative, A + B vs A @ B): I solved both, so ask again. Switched to hands-on mode after three "do it for me" in a row and did well: ran scripts in learning-artifacts/, explained temperature, loss and underflow in own words. Only touched on: normal distribution. Not covered: conditional probability, expected value, variance. |
| 2026-12-13 | 01-math-foundations/14-norms-and-distances | 1/3 | Warm-up 2/2 alone: negative derivative and matrix order both correct, cleared from review. Hands-on parts all right: cosine beats L2 when document length differs, L1 gives exact zeros and L2 only shrinks. Missed the two topics that were only explained in a table, without code (Wasserstein vs KL, Mahalanobis). |
| 2026-12-13 | 02-ml-fundamentals/01-what-is-machine-learning | 2/3 | Warm-up: picked the right outlier (Mahalanobis idea), but guessed KL changes when non-overlapping distributions move apart. Read the overfitting experiment correctly (100% / 73.1% vs 79.5% / 81.6%) and chose the model that does better on new data. Missed: called customer segmentation without labels supervised classification. |
| 2026-12-13 | 02-ml-fundamentals/09-model-evaluation | 2/3 | Warm-up 2/2: classification vs clustering now correct, cleared from review. Read the threshold experiment right (99% accuracy with 0 spam caught; higher threshold raised precision, lowered recall) and AUC 0.50 vs 0.98. Missed K-fold in the quiz (said no point is ever used for validation) right after reading "1 time each" correctly from the script. |
| 2026-12-13 | 03-deep-learning-core/01-the-perceptron | 3/3 | Warm-up not attempted: I solved the K-fold fill-in and the RAG precision/recall question (2 needed chunks among 5 retrieved). Ran the AND/OR/XOR script and found the AND output neuron for XOR alone. Skipped "what happens when the guess is right" at first, then got it in the quiz. |
| 2026-12-14 | 03-deep-learning-core/02-multi-layer-networks | 2/3 | Warm-up: ran the retrieval script and read precision/recall right for 2 and 8 chunks, but gave no guess and skipped finding the best k (5). Asked me to read the W1 shape, then got the (3, 2) quiz question alone. Read the curve-fitting errors right (0.189, 0.015, 0.001), but in the quiz said the Universal Approximation Theorem is about training time. |
| 2026-12-14 | 05-nlp-foundations-to-advanced/01-text-processing | 3/3 | Warm-up 1/2: Universal Approximation Theorem now correct, cleared from review; swapped precision and recall (chose 3/4 and 3/6 the wrong way round). Saw that an A-Z regex breaks Vietnamese words (17 tokens vs 8) and said alone that queries and documents must be processed the same way. |
| 2026-12-14 | 05-nlp-foundations-to-advanced/02-bag-of-words-tfidf | 2/3 | Warm-up not attempted (precision/recall fractions, query preprocessing): I solved both. Read the ranking experiment right (counting puts "wifi" first, TF-IDF puts "hoàn tiền" first; rarest word has the highest idf). Asked me to solve the weaknesses exercise, then missed that same idea in the quiz (said TF-IDF is undefined for stopwords). |
| 2026-12-14 | 05-nlp-foundations-to-advanced/03-word-embeddings-word2vec | 3/3 | Warm-up not attempted: I solved both. Trained a tiny Word2Vec (refund vs hoàn_tiền 0.26 to 0.98) and worked out alone that one fixed vector per word cannot tell the meanings of "đá" apart. |
| 2026-12-14 | 05-nlp-foundations-to-advanced/10-attention-mechanism | 2/3 | Warm-up 0/1: said missing needed chunks means low precision (it is recall). Read the attention weights right and explained alone why "đá" leans to the cold-drink meaning (next to nước and lạnh). Missed masking in the quiz (chose pruning heads) right after seeing padding go from 21.6% to 0%. |
| 2026-12-14 | 05-nlp-foundations-to-advanced/14-information-retrieval-search | 3/3 | Warm-up 0/1: called extra useless chunks low recall (it is low precision). Now taught as "thiếu -> recall (độ phủ), thừa -> precision (độ chuẩn)". Saw keyword search fail on "refund" and meaning search fail on "E17", hybrid first in both. Worked out alone that a small chunk without its section makes the LLM promise a refund on sale items. |
| 2026-12-14 | 05-nlp-foundations-to-advanced/19-subword-tokenization | 3/3 | Warm-up 0/1: 1 of 4 needed chunks retrieved, nothing extra; called it low precision (it is recall, 25%). Asked me to solve the BPE merge exercise (lowest: 7, 3, 2 tokens). Ran the byte script and said alone that accents make Vietnamese take more bytes. |
| 2026-12-14 | 05-nlp-foundations-to-advanced/22-embedding-models-deep-dive | 3/3 | Warm-up 1/1: ran the retrieval script with 1 chunk and said alone that recall is low because too little was retrieved. Explained alone why Matryoshka survives truncation (information moved to the first numbers). Picked model A from the leaderboard, then B from own data. Asked me to solve why dense confuses E17 with E42 and what to add (sparse), then got the SPLADE quiz question right. |
| 2026-12-14 | 05-nlp-foundations-to-advanced/23-chunking-strategies-rag | 2/3 | Warm-up 1/1: 8 chunks retrieved, said alone that precision is low because too much was retrieved; both directions now right, cleared from review. Read all three scripts right: recursive keeps the answer whole, a minimum length merges fragments, late chunking knows what "nó" refers to because it reads the whole document first. Missed the minimum-length question in the quiz (chose "prevents overlap") after reading it correctly from the script. |
| 2026-12-14 | 05-nlp-foundations-to-advanced/27-llm-evaluation-frameworks | 3/3 | Warm-up 0/1: chose overlap instead of minimum length again. At first called the off-topic answer made up; after a rerun, read faithfulness 50% / relevance 100% right and said alone that relevance does not reveal the invented claim. Asked me to solve the report exercise (mean 0.86 hides a 0.00; new judge version drops it to 0.74), then got both ideas right in the quiz. |
| 2026-12-14 | 07-transformers-deep-dive/02-self-attention-from-scratch | 2/3 | Warm-up 1/1: wrong fee in the answer = low faithfulness, cleared from review. First read the wrong row of the attention table (the "mèo" example row instead of "nó"); after the table was marked, read it right, worked out 12 words = 144 cells, and explained the causal mask alone (sữa comes after uống). Told causal mask from padding mask in the quiz, so masking is cleared too. Missed O(n^2) (blamed the feedforward layers) after computing 144 right. |
| 2026-12-14 | 07-transformers-deep-dive/03-multi-head-attention | 0/3 | No quiz.json in this lesson: the 3 questions were written by the tutor. Warm-up (O(n^2)) and the 1 head vs 2 heads exercise not attempted: I solved both. Ran the KV cache script alone (21.5 GB to 2.7 GB, 8 times). Quiz misses: said heads split the sentence, called W_o the causal mask, said GQA deletes old tokens. Lesson number 12 logged on this date, so tiredness may explain part of it. |
| 2026-12-14 | 07-transformers-deep-dive/05-full-transformer | 1/3 | No quiz.json in this lesson: the 3 questions were written by the tutor. Warm-up 1/2: W_o now right, but still said each head reads part of the sentence. In the exercises: read the residual script right (0% vs 74%, "because x is added") and matched encoder to embedding, decoder to answering, alone. Quiz misses: said residual lets words exchange information, and that removing residuals lets words see the future. Got cross-attention right. Answers look rushed late in a long day. |
| 2026-12-14 | 11-llm-engineering/01-prompt-engineering | 2/3 | Warm-up 1/1: model without positions lacks order information. Spotted that the prompt was missing constraints, then wrote the rule "say you do not know and invite the customer to call the shop" once given a fill-in frame. Ran the prompt script and read 3/5 vs 4/5 right, but did not say which case prompt 2 broke (too strict a rule refused "bought 5 days ago"). Quiz miss: would judge a prompt by latency and tokens on one sample. |

## Review queue
- 01-math-foundations/14-norms-and-distances: KL stays infinite when distributions do not overlap, Wasserstein still grows with the gap. Low priority for RAG.
- 02-ml-fundamentals/09-model-evaluation: K-fold (each point is validation exactly once and training K - 1 times, whatever K is)
- 05-nlp-foundations-to-advanced/02-bag-of-words-tfidf: what bag of words and TF-IDF miss (word order and negation, synonyms); stopwords get a low score, not an undefined one
- 05-nlp-foundations-to-advanced/23-chunking-strategies-rag: minimum chunk length in semantic chunking (merges tiny fragments that mean nothing alone) vs overlap (neighbouring chunks share some text). Missed again in the lesson 27 warm-up. Use the cue "tối thiểu -> gộp, overlap -> chép lại".
- 07-transformers-deep-dive/02-self-attention-from-scratch: why attention is O(n^2) (every word is compared with every word, so the table is n x n; feedforward handles each word separately, so it only grows as n)
- 07-transformers-deep-dive/03-multi-head-attention: every head reads the whole sentence (the vector dimensions are split, not the words); missed twice, explained as "reads all 6 words, then focuses on one". GQA = several Q heads share one K, V pair. W_o cleared.
- 07-transformers-deep-dive/05-full-transformer: what each part does. Attention = words exchange information (the only part that does); residual = keeps the original information; causal mask = hides later words; position = word order. Try a matching exercise on a fresh day.
- 11-llm-engineering/01-prompt-engineering: how to prove a prompt change is better (run both prompts on the same varied test set and compare scores; latency and tokens only measure speed and cost; a fix can break another case)
