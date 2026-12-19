<!--lint disable awesome-heading awesome-toc-->

<h1 align="center">
  <img src="assets/banner.svg" alt="Free AI APIs: 100+ free APIs in 15 categories" width="880">
</h1>

<div align="center">

**A collective list of free AI APIs for developers. No credit card required.**

[![Awesome](https://awesome.re/badge-flat2.svg)](https://awesome.re) ![Stars](https://img.shields.io/github/stars/OuterSpacee/free-ai-apis?style=flat&color=3FB950&label=stars) ![Last updated](https://img.shields.io/github/last-commit/OuterSpacee/free-ai-apis?style=flat&color=8B949E&label=last%20updated) ![APIs listed](https://img.shields.io/badge/APIs-100+-3FB950?style=flat)

**[Browse the categories](#contents)** · **[Submit an API](../../issues/new)** · **[Contributing guide](CONTRIBUTING.md)**

Auth column: `apiKey` free key &nbsp;·&nbsp; `None` no sign-up &nbsp;·&nbsp; `OAuth` account login

</div>

## Contents

| Area | Categories |
|---|---|
| **Text and code** | [LLM / Text Generation](#llm--text-generation) `16` · [Code Generation](#code-generation) `5` · [Summarization / Extraction](#summarization--extraction) `7` · [Translation](#translation) `5` · [Embeddings](#embeddings) `8` |
| **Images and video** | [Image Generation](#image-generation) `5` · [Image Recognition / Vision](#image-recognition--vision) `6` · [Video Generation](#video-generation) `2` |
| **Audio** | [Speech-to-Text](#speech-to-text) `9` · [Text-to-Speech](#text-to-speech) `8` · [Music / Audio Generation](#music--audio-generation) `3` |
| **Platforms and safety** | [Search / RAG](#search--rag) `13` · [Model Hosting / Inference](#model-hosting--inference) `6` · [Multi-Modal Aggregators](#multi-modal-aggregators) `3` · [Moderation / Safety](#moderation--safety) `4` |

If this saves you money, a star helps other people find it.

---

<a name="llm--text-generation"></a>
<img src="assets/sections/llm--text-generation.svg" alt="LLM / Text Generation" width="100%">

| API | Description | Free Tier | Auth | Docs |
|-----|-------------|-----------|------|------|
| [Google AI Studio](https://aistudio.google.com) | Gemini models via Gemini API | Free tier, limits vary by model (see AI Studio) | `apiKey` | [Docs](https://ai.google.dev/gemini-api/docs) |
| [Groq](https://groq.com) | Ultra-fast inference (Llama, Mixtral) | Free plan, e.g. gpt-oss-120b: 30 req/min, 1K req/day | `apiKey` | [Docs](https://console.groq.com/docs) |
| [OpenRouter](https://openrouter.ai) | 100+ models, some free | `:free` models: 20 req/min, 50 req/day (1,000 with $10+ credits) | `apiKey` | [Docs](https://openrouter.ai/docs) |
| [Hugging Face](https://huggingface.co) | 500K+ open-source models | Pay-as-you-go credits (PRO includes $2/month) | `apiKey` | [Docs](https://huggingface.co/docs/api-inference) |
| [Cohere](https://cohere.com) | Command R models | Trial keys: 1,000 calls/month, 20 req/min | `apiKey` | [Docs](https://docs.cohere.com) |
| [Fireworks AI](https://fireworks.ai) | Fast open-source inference | $1 free credits | `apiKey` | [Docs](https://docs.fireworks.ai) |
| [DeepInfra](https://deepinfra.com) | Serverless model inference | Free credits on signup | `apiKey` | [Docs](https://docs.deepinfra.com) |
| [Ollama](https://ollama.com) | Run LLMs locally | Unlimited (local) | `None` | [Docs](https://github.com/ollama/ollama/blob/main/docs/api.md) |
| [LM Studio](https://lmstudio.ai) | Local model server | Unlimited (local) | `None` | [Docs](https://lmstudio.ai/docs) |
| [Puter](https://puter.com) | Free LLM API in browser | Free for developers, no API key; each user signs in with a Puter account (free monthly allowance) | `None` | [Docs](https://developer.puter.com/tutorials/free-llm-api/) |
| [SambaNova](https://sambanova.ai) | Fast inference platform | Free tier without a payment method (rate limited per model, see docs) | `apiKey` | [Docs](https://docs.sambanova.ai) |
| [Novita AI](https://novita.ai) | LLM and image APIs | $0.50 free credits | `apiKey` | [Docs](https://docs.novita.ai/guides/introduction) |
| [Kado](https://kado.so) | OpenAI-compatible, ad-supported LLM gateway for consumer apps (needs an end-user ID per request) | $0 tier, no card: per-user daily limits, ads shown to your users | `apiKey` | [Docs](https://kado.so/docs) |
| [NVIDIA NIM](https://build.nvidia.com) | Hosted Llama, DeepSeek, Qwen, Nemotron and more, OpenAI-compatible | Free prototyping access via NVIDIA Developer Program, rate limited | `apiKey` | [Docs](https://docs.api.nvidia.com) |
| [Cloudflare Workers AI](https://developers.cloudflare.com/workers-ai/) | Serverless open-source LLMs, image and speech models | 10,000 Neurons/day free | `apiKey` | [Docs](https://developers.cloudflare.com/workers-ai/) |
| [Z.ai (Zhipu)](https://z.ai) | GLM models via API | GLM-4.7-Flash, GLM-4.5-Flash and GLM-4.6V-Flash are free | `apiKey` | [Docs](https://docs.z.ai) |
| [Vaaya](https://vaaya.ai/free-llm-api?utm_source=github&utm_medium=list&utm_campaign=free-llm-api&utm_content=outerspacee) | OpenAI-compatible: GPT-OSS 120B, DeepSeek V4 Flash (1M context), Gemma 4 26B, GPT-OSS 20B | 200K tokens/day and 30 req/min per account, no card; one key per GitHub account 90+ days old | `apiKey` | [Docs](https://vaaya.ai/free-llm-api) |

<p align="right"><a href="#contents">Back to top</a></p>

<a name="image-generation"></a>
<img src="assets/sections/image-generation.svg" alt="Image Generation" width="100%">

| API | Description | Free Tier | Auth | Docs |
|-----|-------------|-----------|------|------|
| [Stability AI](https://stability.ai) | Stable Diffusion models | 25 free credits for new accounts | `apiKey` | [Docs](https://docs.stability.ai) |
| [Leonardo AI](https://leonardo.ai) | Image generation + editing | 150 tokens/day | `apiKey` | [Docs](https://docs.leonardo.ai) |
| [Hugging Face](https://huggingface.co) | Stable Diffusion via API | Pay-as-you-go credits (PRO includes $2/month) | `apiKey` | [Docs](https://huggingface.co/docs/api-inference) |
| [Pollinations](https://pollinations.ai) | Image and text generation | API key required; some models free, others need paid Pollen | `apiKey` | [Docs](https://github.com/pollinations/pollinations) |
| [Clipdrop](https://clipdrop.co) | Image editing APIs | 100 calls/day | `apiKey` | [Docs](https://clipdrop.co/apis/docs) |

<p align="right"><a href="#contents">Back to top</a></p>

<a name="speech-to-text"></a>
<img src="assets/sections/speech-to-text.svg" alt="Speech-to-Text" width="100%">

| API | Description | Free Tier | Auth | Docs |
|-----|-------------|-----------|------|------|
| [Deepgram](https://deepgram.com) | Fast, accurate transcription | $200 free credits | `apiKey` | [Docs](https://developers.deepgram.com) |
| [AssemblyAI](https://assemblyai.com) | Transcription + analysis | $50 free credits on signup, no card | `apiKey` | [Docs](https://www.assemblyai.com/docs) |
| [Google Cloud Speech](https://cloud.google.com/speech-to-text) | Google's speech recognition | 60 min/month free | `apiKey` | [Docs](https://docs.cloud.google.com/speech-to-text/docs) |
| [Whisper (OpenAI)](https://platform.openai.com) | Multilingual recognition | Via Hugging Face (free) | `apiKey` | [Docs](https://developers.openai.com/api/docs/guides/speech-to-text) |
| [Whisper (Local)](https://github.com/openai/whisper) | Self-hosted Whisper | Unlimited (local) | `None` | [Docs](https://github.com/openai/whisper) |
| [Vosk](https://alphacephei.com/vosk/) | Offline speech recognition | Unlimited (local) | `None` | [Docs](https://alphacephei.com/vosk/server) |
| [SpeechBrain](https://speechbrain.github.io) | Open-source speech toolkit | Unlimited (local) | `None` | [Docs](https://speechbrain.github.io) |
| [Speechmatics](https://www.speechmatics.com) | Transcription in 55+ languages | $100 free credits on signup | `apiKey` | [Docs](https://docs.speechmatics.com) |
| [Gladia](https://www.gladia.io) | Async and real-time transcription | €50 free credits for new accounts, valid one year | `apiKey` | [Docs](https://docs.gladia.io) |
| [Vaaya](https://vaaya.ai/free-speech-to-text-api?utm_source=github&utm_medium=list&utm_campaign=free-llm-api&utm_content=outerspacee) | Whisper Large v3 Turbo on an OpenAI-compatible `/audio/transcriptions` | 30 min of audio/day, no card | `apiKey` | [Docs](https://vaaya.ai/free-speech-to-text-api) |

<p align="right"><a href="#contents">Back to top</a></p>

<a name="text-to-speech"></a>
<img src="assets/sections/text-to-speech.svg" alt="Text-to-Speech" width="100%">

| API | Description | Free Tier | Auth | Docs |
|-----|-------------|-----------|------|------|
| [ElevenLabs](https://elevenlabs.io) | Ultra-realistic voice synthesis | 10K chars/month | `apiKey` | [Docs](https://elevenlabs.io/docs) |
| [Google Cloud TTS](https://cloud.google.com/text-to-speech) | Google's text-to-speech | 4M chars/month free | `apiKey` | [Docs](https://docs.cloud.google.com/text-to-speech/docs) |
| [Amazon Polly](https://aws.amazon.com/polly/) | AWS text-to-speech | 5M chars/month (12 months) | `apiKey` | [Docs](https://docs.aws.amazon.com/polly/) |
| [Cartesia](https://cartesia.ai) | Low-latency voice synthesis | 20K credits/month | `apiKey` | [Docs](https://docs.cartesia.ai) |
| [Coqui TTS (Local)](https://github.com/coqui-ai/TTS) | Open-source TTS | Unlimited (local) | `None` | [Docs](https://docs.coqui.ai/en/latest/) |
| [Piper (Local)](https://github.com/OHF-Voice/piper1-gpl) | Fast local TTS | Unlimited (local) | `None` | [Docs](https://github.com/OHF-Voice/piper1-gpl) |
| [Bark (Local)](https://github.com/suno-ai/bark) | Multilingual TTS | Unlimited (local) | `None` | [Docs](https://github.com/suno-ai/bark) |
| [Unreal Speech](https://unrealspeech.com) | Text-to-speech API with natural voices | Free plan: 250K characters | `apiKey` | [Docs](https://docs.unrealspeech.com/reference/getting-started-with-our-api) |
| [Vaaya](https://vaaya.ai/free-text-to-speech-api?utm_source=github&utm_medium=list&utm_campaign=free-llm-api&utm_content=outerspacee) | Kokoro 82M, 54 voices incl. Hindi, on an OpenAI-compatible `/audio/speech` | 5,000 characters/day, no card | `apiKey` | [Docs](https://vaaya.ai/free-text-to-speech-api) |

<p align="right"><a href="#contents">Back to top</a></p>

<a name="embeddings"></a>
<img src="assets/sections/embeddings.svg" alt="Embeddings" width="100%">

| API | Description | Free Tier | Auth | Docs |
|-----|-------------|-----------|------|------|
| [Google AI Studio](https://aistudio.google.com) | Gemini embeddings | Included in free tier | `apiKey` | [Docs](https://ai.google.dev/gemini-api/docs/embeddings) |
| [Voyage AI](https://voyageai.com) | High-quality embeddings | 200M free tokens (current models) | `apiKey` | [Docs](https://docs.voyageai.com) |
| [Cohere](https://cohere.com) | Embed v4 (multilingual) | Rate-limited free tier | `apiKey` | [Docs](https://docs.cohere.com/reference/embed) |
| [Hugging Face](https://huggingface.co) | 1000s of embedding models | Pay-as-you-go credits (PRO includes $2/month) | `apiKey` | [Docs](https://huggingface.co/docs/api-inference) |
| [Jina AI](https://jina.ai) | Embeddings API | 1M tokens free | `apiKey` | [Docs](https://jina.ai/embeddings/) |
| [Nomic](https://nomic.ai) | Open-source embeddings | Free API tier | `apiKey` | [Docs](https://docs.nomic.ai) |
| [Mixedbread](https://www.mixedbread.com) | Embeddings and rerankers | $5 one-time credits, no card | `apiKey` | [Docs](https://www.mixedbread.com/docs) |
| [Ollama](https://ollama.com) | Local embedding models | Unlimited (local) | `None` | [Docs](https://github.com/ollama/ollama/blob/main/docs/api.md) |
| [Vaaya](https://vaaya.ai/free-llm-api?utm_source=github&utm_medium=list&utm_campaign=free-llm-api&utm_content=outerspacee) | Qwen3 Embedding 8B (multilingual) on an OpenAI-compatible `/embeddings` | 1M tokens/day, no card | `apiKey` | [Docs](https://vaaya.ai/free-llm-api) |

<p align="right"><a href="#contents">Back to top</a></p>

<a name="image-recognition--vision"></a>
<img src="assets/sections/image-recognition--vision.svg" alt="Image Recognition / Vision" width="100%">

| API | Description | Free Tier | Auth | Docs |
|-----|-------------|-----------|------|------|
| [Google Cloud Vision](https://cloud.google.com/vision) | Object detection, OCR | 1,000 units/month | `apiKey` | [Docs](https://docs.cloud.google.com/vision/docs) |
| [Google AI Studio](https://aistudio.google.com) | Gemini vision (multimodal) | Included in free tier | `apiKey` | [Docs](https://ai.google.dev/gemini-api/docs) |
| [Roboflow](https://roboflow.com) | Custom vision models | 1,000 inferences/month | `apiKey` | [Docs](https://docs.roboflow.com) |
| [Hugging Face](https://huggingface.co) | Vision transformers | Pay-as-you-go credits (PRO includes $2/month) | `apiKey` | [Docs](https://huggingface.co/docs/api-inference) |
| [Surya (Local)](https://github.com/datalab-to/surya) | OCR + layout detection | Unlimited (local) | `None` | [Docs](https://github.com/datalab-to/surya) |
| [OCR.space](https://ocr.space/ocrapi) | OCR API for images and PDFs | 25,000 req/month, 500/day per IP | `apiKey` | [Docs](https://ocr.space/ocrapi) |

<p align="right"><a href="#contents">Back to top</a></p>

<a name="video-generation"></a>
<img src="assets/sections/video-generation.svg" alt="Video Generation" width="100%">

| API | Description | Free Tier | Auth | Docs |
|-----|-------------|-----------|------|------|
| [Kling AI](https://kling.ai) | High-quality video gen | Free daily credits | `apiKey` | [Docs](https://kling.ai/dev) |
| [Hugging Face](https://huggingface.co) | Open-source video models | Pay-as-you-go credits (PRO includes $2/month) | `apiKey` | [Docs](https://huggingface.co/docs/api-inference) |

<p align="right"><a href="#contents">Back to top</a></p>

<a name="music--audio-generation"></a>
<img src="assets/sections/music--audio-generation.svg" alt="Music / Audio Generation" width="100%">

| API | Description | Free Tier | Auth | Docs |
|-----|-------------|-----------|------|------|
| [Suno](https://suno.com) | Full song generation | 5 songs/day | `OAuth` | [Docs](https://suno.com) |
| [Udio](https://udio.com) | AI music generation | Limited free credits | `OAuth` | [Docs](https://udio.com) |
| [AudioCraft (Local)](https://github.com/facebookresearch/audiocraft) | Meta's audio generation | Unlimited (local) | `None` | [Docs](https://github.com/facebookresearch/audiocraft) |

<p align="right"><a href="#contents">Back to top</a></p>

<a name="translation"></a>
<img src="assets/sections/translation.svg" alt="Translation" width="100%">

| API | Description | Free Tier | Auth | Docs |
|-----|-------------|-----------|------|------|
| [DeepL](https://deepl.com) | High-quality translation | 1M characters once on the Developer plan, no card (the 500K/month Free plan is closed to new accounts) | `apiKey` | [Docs](https://developers.deepl.com/docs/getting-started/quickstart) |
| [Google Translate](https://cloud.google.com/translate) | Google's translation | 500K chars/month | `apiKey` | [Docs](https://docs.cloud.google.com/translate/docs) |
| [LibreTranslate](https://libretranslate.com) | Open-source translation | Free API (rate limited) | `None` | [Docs](https://github.com/LibreTranslate/LibreTranslate) |
| [MyMemory](https://mymemory.translated.net) | Translation memory API | 5,000 words/day | `None` | [Docs](https://mymemory.translated.net/doc/) |
| [Lingva](https://lingva.ml) | Google Translate alternative | Unlimited (no tracking) | `None` | [Docs](https://github.com/thedaviddelta/lingva-translate) |

<p align="right"><a href="#contents">Back to top</a></p>

<a name="summarization--extraction"></a>
<img src="assets/sections/summarization--extraction.svg" alt="Summarization / Extraction" width="100%">

| API | Description | Free Tier | Auth | Docs |
|-----|-------------|-----------|------|------|
| [Google AI Studio](https://aistudio.google.com) | Summarize with Gemini | Included in free tier | `apiKey` | [Docs](https://ai.google.dev/gemini-api/docs) |
| [Hugging Face](https://huggingface.co) | Summarization models | Pay-as-you-go credits (PRO includes $2/month) | `apiKey` | [Docs](https://huggingface.co/docs/api-inference) |
| [Firecrawl](https://firecrawl.dev) | Web scraping for LLMs | 1,000 free credits/month | `apiKey` | [Docs](https://docs.firecrawl.dev) |
| [Diffbot](https://diffbot.com) | Structured data extraction | 10K pages free trial | `apiKey` | [Docs](https://www.diffbot.com/docs/) |
| [Unstructured](https://unstructured.io) | Document parsing | Free API tier | `apiKey` | [Docs](https://docs.unstructured.io) |
| [LlamaParse](https://www.llamaindex.ai/llamaparse) | Document parsing for LLMs | 10K credits/month | `apiKey` | [Docs](https://docs.cloud.llamaindex.ai) |
| [Jina Reader](https://jina.ai/reader/) | Convert any URL to LLM-ready text | Free without a key (20 req/min); higher limits with a free key | `None` | [Docs](https://jina.ai/reader/) |

<p align="right"><a href="#contents">Back to top</a></p>

<a name="code-generation"></a>
<img src="assets/sections/code-generation.svg" alt="Code Generation" width="100%">

| API | Description | Free Tier | Auth | Docs |
|-----|-------------|-----------|------|------|
| [Google AI Studio](https://aistudio.google.com) | Code with Gemini | Included in free tier | `apiKey` | [Docs](https://ai.google.dev/gemini-api/docs) |
| [Groq](https://groq.com) | Fast code generation | 1,000 req/day | `apiKey` | [Docs](https://console.groq.com/docs) |
| [DeepSeek](https://platform.deepseek.com) | DeepSeek Coder models | Low-cost (~free level) | `apiKey` | [Docs](https://platform.deepseek.com/docs) |
| [Hugging Face](https://huggingface.co) | StarCoder, CodeLlama | Pay-as-you-go credits (PRO includes $2/month) | `apiKey` | [Docs](https://huggingface.co/docs/api-inference) |
| [Tabby (Local)](https://github.com/TabbyML/tabby) | Self-hosted code assist | Unlimited (local) | `None` | [Docs](https://www.tabbyml.com) |

<p align="right"><a href="#contents">Back to top</a></p>

<a name="search--rag"></a>
<img src="assets/sections/search--rag.svg" alt="Search / RAG" width="100%">

| API | Description | Free Tier | Auth | Docs |
|-----|-------------|-----------|------|------|
| [Tavily](https://tavily.com) | Search API for AI agents | 1,000 searches/month | `apiKey` | [Docs](https://docs.tavily.com) |
| [Exa](https://exa.ai) | AI-native search API | $10 free credits/month (~2,500 Lite searches) | `apiKey` | [Docs](https://exa.ai/docs) |
| [Brave Search API](https://brave.com/search/api/) | Privacy-focused search | $5 free credits/month (~1,000 queries); card required for verification | `apiKey` | [Docs](https://api.search.brave.com/app/documentation/) |
| [SerpApi](https://serpapi.com) | Search engine results | 250 searches/month | `apiKey` | [Docs](https://serpapi.com/search-api) |
| [Pinecone](https://www.pinecone.io) | Managed vector database + hosted embeddings | Starter plan: 2 GB storage, 5M embedding tokens/month | `apiKey` | [Docs](https://docs.pinecone.io) |
| [Upstash Vector](https://upstash.com/vector) | Serverless vector database with built-in embeddings | Free plan: 10K queries/updates per day, 1 GB data | `apiKey` | [Docs](https://upstash.com/docs/vector) |
| [Weaviate Cloud](https://weaviate.io/pricing) | Managed vector database | Free plan, no card: one shared cluster with object and storage limits | `apiKey` | [Docs](https://docs.weaviate.io) |
| [Qdrant Cloud](https://qdrant.tech/cloud/) | Managed vector database | Free cluster: 1 GB RAM, 4 GB disk | `apiKey` | [Docs](https://qdrant.tech/documentation/) |
| [Supabase](https://supabase.com) | Postgres with pgvector for embeddings | Free plan: 500 MB DB, 2 projects | `apiKey` | [Docs](https://supabase.com/docs/guides/ai) |
| [SearXNG (Local)](https://github.com/searxng/searxng) | Self-hosted metasearch | Unlimited (local) | `None` | [Docs](https://docs.searxng.org) |
| [Serper](https://serper.dev) | Google search results API | 2,500 free queries once, no card | `apiKey` | [Docs](https://serper.dev/playground) |
| [LangSearch](https://langsearch.com) | Web search API for AI agents | Free plan with all features, daily token allowance | `apiKey` | [Docs](https://docs.langsearch.com) |
| [Linkup](https://www.linkup.so) | Web search and page fetch API for AI | 4,000 free queries | `apiKey` | [Docs](https://docs.linkup.so) |

<p align="right"><a href="#contents">Back to top</a></p>

<a name="moderation--safety"></a>
<img src="assets/sections/moderation--safety.svg" alt="Moderation / Safety" width="100%">

| API | Description | Free Tier | Auth | Docs |
|-----|-------------|-----------|------|------|
| [OpenAI Moderation](https://platform.openai.com) | Content moderation | Free (unlimited) | `apiKey` | [Docs](https://developers.openai.com/api/docs/guides/moderation) |
| [Sightengine](https://sightengine.com) | Image, video and text moderation | 2,000 operations/month (500/day) | `apiKey` | [Docs](https://sightengine.com/docs) |
| [Hugging Face](https://huggingface.co) | Toxicity/sentiment models | Pay-as-you-go credits (PRO includes $2/month) | `apiKey` | [Docs](https://huggingface.co/docs/api-inference) |
| [LLM Guard (Local)](https://github.com/protectai/llm-guard) | LLM input/output security | Unlimited (local) | `None` | [Docs](https://protectai.github.io/llm-guard/) |

<p align="right"><a href="#contents">Back to top</a></p>

<a name="model-hosting--inference"></a>
<img src="assets/sections/model-hosting--inference.svg" alt="Model Hosting / Inference" width="100%">

| API | Description | Free Tier | Auth | Docs |
|-----|-------------|-----------|------|------|
| [Hugging Face Spaces](https://huggingface.co/spaces) | Host ML apps (Gradio/Streamlit) | Free CPU instances | `None` | [Docs](https://huggingface.co/docs/hub/spaces) |
| [Replicate](https://replicate.com) | Run any model via API | Select models free to try; billing required after a short trial | `apiKey` | [Docs](https://replicate.com/docs) |
| [Google Colab](https://colab.research.google.com) | Free GPU notebooks | Free T4 GPU | `OAuth` | [Docs](https://colab.research.google.com) |
| [Kaggle Notebooks](https://kaggle.com) | Free GPU notebooks | 30h GPU/week | `OAuth` | [Docs](https://www.kaggle.com/docs) |
| [Modal](https://modal.com) | Serverless GPU compute for inference | $30 free compute/month | `apiKey` | [Docs](https://modal.com/docs) |
| [Lightning AI](https://lightning.ai) | GPU-powered dev studios | 22 free GPU hours | `OAuth` | [Docs](https://lightning.ai/docs) |

<p align="right"><a href="#contents">Back to top</a></p>

<a name="multi-modal-aggregators"></a>
<img src="assets/sections/multi-modal-aggregators.svg" alt="Multi-Modal Aggregators" width="100%">

| API | Description | Free Tier | Auth | Docs |
|-----|-------------|-----------|------|------|
| [OpenRouter](https://openrouter.ai) | Unified API for 100+ models | Free models available | `apiKey` | [Docs](https://openrouter.ai/docs) |
| [LiteLLM](https://github.com/BerriAI/litellm) | Unified proxy for all providers | Unlimited (self-hosted) | `None` | [Docs](https://docs.litellm.ai) |
| [Puter](https://puter.com) | Free AI in browser | Free for developers, no API key; each user signs in with a Puter account (free monthly allowance) | `None` | [Docs](https://developer.puter.com) |

<p align="right"><a href="#contents">Back to top</a></p>

---

## Contributing

Found a free API we missed? See [CONTRIBUTING.md](CONTRIBUTING.md) for how to add it.

## License

[CC0 1.0 Universal](LICENSE) - Public Domain.

---

## Also By OuterSpacee

| Project | Description |
|---------|-------------|
| [Awesome AI Tools](https://github.com/OuterSpacee/awesome-ai-tools) | 280+ AI tools in 22 categories |
| [Build Your Own AI](https://github.com/OuterSpacee/build-your-own-ai) | 150+ tutorials for building AI projects from scratch |
| [AI Engineering Handbook](https://github.com/OuterSpacee/ai-engineering-handbook) | Everything you need to build production AI apps |
| [aimsg](https://github.com/OuterSpacee/aimsg) | AI-powered git commit messages — free with Ollama |
| [claykit](https://github.com/OuterSpacee/claykit) | Headless 3D modeling for AI agents: one small binary, STL/STEP/GLB export, MCP server |
| [tinyeda](https://github.com/OuterSpacee/tinyeda) | Circuit script to checked schematic, routed board and Gerbers, for AI agents |
| [tinyoffice](https://github.com/OuterSpacee/tinyoffice) | Read, create, edit and render Word, Excel and PowerPoint files without an office suite |
| [mathreel](https://github.com/OuterSpacee/mathreel) | Math explainer animations from a short script: TeX, plots, GIF/MP4 |
