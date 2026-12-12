#!/usr/bin/env python3
"""Build the CV master docx. Run once to create Prit_Dhanani_CV.docx.

After this, edit the .docx directly (Word/LibreOffice) and regenerate the PDF:
  soffice --headless --convert-to pdf --outdir .. Prit_Dhanani_CV.docx
"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.opc.constants import RELATIONSHIP_TYPE

INK = RGBColor(0x16, 0x24, 0x3A)
MUTED = RGBColor(0x53, 0x60, 0x7A)
LINK = RGBColor(0x2B, 0x47, 0xD9)

doc = Document()
for section in doc.sections:
    section.top_margin = Cm(1.0)
    section.bottom_margin = Cm(0.6)
    section.left_margin = Cm(1.4)
    section.right_margin = Cm(1.4)

style = doc.styles["Normal"]
style.font.name = "Calibri"
style.font.size = Pt(9.5)
style.paragraph_format.space_after = Pt(2)


def para(text="", size=10, bold=False, color=None, space_after=2, align=None):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    if text:
        r = p.add_run(text)
        r.bold = bold
        r.font.size = Pt(size)
        if color:
            r.font.color.rgb = color
    return p


def heading(text):
    p = para(text.upper(), size=10, bold=True, color=INK, space_after=2)
    p.paragraph_format.space_before = Pt(2)
    pPr = p._p.get_or_add_pPr()
    borders = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:color"), "C8D0DA")
    bottom.set(qn("w:space"), "2")
    borders.append(bottom)
    pPr.append(borders)
    return p


def add_hyperlink(paragraph, url, text, size=10, bold=False, color=LINK):
    r_id = paragraph.part.relate_to(url, RELATIONSHIP_TYPE.HYPERLINK, is_external=True)
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)
    run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    c = OxmlElement("w:color")
    c.set(qn("w:val"), "%02X%02X%02X" % (color[0], color[1], color[2]) if isinstance(color, tuple) else "2B47D9")
    rPr.append(c)
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    rPr.append(u)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(int(size * 2)))
    rPr.append(sz)
    if bold:
        b = OxmlElement("w:b")
        rPr.append(b)
    run.append(rPr)
    t = OxmlElement("w:t")
    t.text = text
    run.append(t)
    hyperlink.append(run)
    paragraph._p.append(hyperlink)



def para_tech(text):
    p = para(text, size=8.5, color=MUTED, space_after=1)
    return p

def bullet(text, size=9.5):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(1)
    r = p.add_run(text)
    r.font.size = Pt(size)
    return p


def job(title, org, dates, right=True):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(5)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.tab_stops.add_tab_stop(Cm(18.2), WD_TAB_ALIGNMENT.RIGHT)
    r = p.add_run(title)
    r.bold = True
    r.font.size = Pt(10)
    r2 = p.add_run(f" - {org}")
    r2.font.size = Pt(10)
    r3 = p.add_run(f"\t{dates}")
    r3.italic = True
    r3.font.size = Pt(9.5)
    r3.font.color.rgb = MUTED


# ---------- Header ----------
para("Prit Dhanani", size=21, bold=True, color=INK, space_after=0)
para("AI Engineer | AI System Design & Agentic LLM Systems", size=11, bold=True, color=MUTED, space_after=4)

contact = doc.add_paragraph()
contact.paragraph_format.space_after = Pt(2)
def csep():
    r = contact.add_run("  ·  ")
    r.font.size = Pt(9)
    r.font.color.rgb = MUTED
r = contact.add_run("Hof, Bavaria, Germany")
r.font.size = Pt(9)
csep()
add_hyperlink(contact, "mailto:Dhananipreet101@gmail.com", "Dhananipreet101@gmail.com", size=9)
csep()
r = contact.add_run("+49 15510359144")
r.font.size = Pt(9)
csep()
add_hyperlink(contact, "https://www.linkedin.com/in/prit-dhanani/", "LinkedIn", size=9)
csep()
add_hyperlink(contact, "https://github.com/preetdhanani", "GitHub", size=9)
csep()
add_hyperlink(contact, "https://huggingface.co/Prit84697", "Hugging Face", size=9)
csep()
add_hyperlink(contact, "https://portfolioprit.vercel.app/", "Portfolio", size=9)
csep()
add_hyperlink(contact, "https://leetcode.com/u/pd84697/", "LeetCode", size=9)

# ---------- Summary ----------
heading("Summary")
para("M.Sc. AI and Robotics student. Until Nov 2026, Generative AI Engineer (working student) at "
     "INFINITE Mind GmbH, building Python services that connect language models to enterprise data "
     "and tools: RAG with hybrid retrieval and reranking, schema-validated structured outputs and "
     "agentic workflows, taken from requirement to testing and deployment with FastAPI, Docker and "
     "GitHub Actions. Open to working student roles and a Master's thesis in agentic AI.", size=10)

# ---------- Experience ----------
heading("Experience")
job("Generative AI Engineer (Working Student)", "INFINITE Mind GmbH, Munich", "Sep 2025 - Nov 2026")
bullet("Designed and deployed enterprise-grade GenAI systems (RAG pipelines, chatbots, agentic workflows) "
       "in Python using LangChain, LlamaIndex and FastAPI, improving information retrieval efficiency by 35%.")
bullet("Built on-premise LLM adaptation and RAG pipelines that run without external APIs, meeting enterprise "
       "privacy and data-residency constraints.")
bullet("Built an LLM-powered agentic system for automated content and business-proposal generation using "
       "LangChain and Python, reducing manual production time by 95% (hours to under 2 minutes).")
bullet("Owned the delivery lifecycle from requirement gathering to deployment for 3 production-ready "
       "systems for enterprise clients.")
job("AI Engineer", "Woxxin Solution Pvt. Ltd, India", "Oct 2023 - Jul 2024")
bullet("Fine-tuned open-source LLMs using PyTorch and LoRA on domain-specific datasets, increasing chatbot "
       "response accuracy by 22%.")
bullet("Owned the complete lifecycle of client-facing AI products as sole engineer, using Azure AI and "
       "Azure OpenAI to deliver custom enterprise chatbot solutions.")
bullet("Developed and productionised predictive ML models with TensorFlow and scikit-learn using Docker "
       "and CI/CD pipelines, shortening deployment cycles by 30%.")
bullet("Designed automated data ingestion and preprocessing pipelines, using MLflow for performance "
       "tracking and drift detection.")

# ---------- Education ----------
heading("Education")
job("M.Sc. AI and Robotics", "Hochschule Hof, Bavaria, Germany", "Mar 2025 - ongoing")
para("Applied Deep Learning, Generative AI, Advanced AI Applications, Industry 4.0 / Data Management, "
     "Predictive Maintenance and Condition Monitoring.", size=9.5, color=MUTED)
job("B.E. Information Technology", "Sarvajanik College of Engineering and Technology (GTU), Surat, India", "2019 - 2023")
para("Grade 1.8 (German grading scale).", size=9.5, color=MUTED)

# ---------- Projects ----------
heading("Selected Projects: Agentic Systems, RAG & Evaluation")

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(2)
p.paragraph_format.space_after = Pt(1)
add_hyperlink(p, "https://github.com/preetdhanani/Tark_browser_agent", "Tark: Browser Agent That Operates the Real Browser", size=10, bold=True, color=INK)
bullet("Chrome MV3 extension operating Chrome from the inside: real CDP input events, viewport-ordered "
       "accessibility snapshots with stable element references, and a perception-action loop over the "
       "Model Context Protocol.")
bullet("Every claim audited against an evidence ledger of visited pages before a run can finish, so "
       "hallucinated answers fail loudly instead of faking success. One interface over Ollama, Claude, "
       "Gemini, GPT and NVIDIA NIM.")
para_tech("Tech: TypeScript, Chrome Debugger Protocol, MCP, Ollama / Anthropic / Gemini / OpenAI / NVIDIA NIM. MIT.")

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(2)
p.paragraph_format.space_after = Pt(1)
add_hyperlink(p, "https://github.com/preetdhanani/Trelis--dacke-engine", "Deck Engine: Schema-Constrained, Verifiable LLM Generation (v1.0.0)", size=10, bold=True, color=INK)
bullet("Designed a structured-output architecture that separates deterministic logic from model output: "
       "layout selection, chart-type resolution and template cloning run in code, while the LLM supplies "
       "only text and data.")
bullet("Enforced per-field constraints at three layers (prompt, JSON schema, post-generation validation) "
       "with an omit-don't-invent rule; a bounded retry loop feeds exact validation errors back and "
       "escalates to human review after repeated failure.")
para_tech("Tech: Python 3.13, Pydantic, JSON Schema, python-pptx, Anthropic and Gemini APIs, Ollama.")

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(2)
p.paragraph_format.space_after = Pt(1)
add_hyperlink(p, "https://github.com/preetdhanani/Mietproof", "Mietproof: BGB Rental Law RAG with Checkable Citations", size=10, bold=True, color=INK)
bullet("Built a RAG system over the German Civil Code (BGB \u00a7\u00a7 535-580a, 298 chunks) that answers rental law "
       "questions in English with citations you can check: hybrid BM25 + multilingual-e5 retrieval fused by "
       "reciprocal rank fusion, measured at 93% hit rate @ 5 (28/30) with 12.5 ms p95 latency.")
bullet("Calibrated scope gate declines off-topic questions before the LLM runs (no tokens, no made-up answers); "
       "a citation verifier maps every [n] to a real \u00a7 and checks every German quote word for word.")
bullet("Evals gate every pull request (90 tests, retrieval gate \u2265 90%); the Diagnose panel exposed a tokenizer "
       "bug that split \u201cK\u00fcndigung\u201d - fixed and re-verified.")
para_tech("Tech: Python, BM25, multilingual-e5, reciprocal rank fusion, pytest, eval gates in CI.")

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(2)
p.paragraph_format.space_after = Pt(1)
add_hyperlink(p, "https://github.com/preetdhanani/Local-llm-training-optimization", "Local LLM Training & Optimization Suite: On-Premise SFT and DPO", size=10, bold=True, color=INK)
bullet("Engineered a privacy-preserving local training platform (FastAPI backend, React dashboard) for SFT "
       "and DPO alignment of 7B/8B models on a single 16 GB GPU, reducing GPU memory footprint by 60% with "
       "NF4/QLoRA, activation checkpointing and paged optimizers.")
bullet("Isolated training jobs in subprocesses so 100% of CUDA VRAM is reclaimed on completion; enforced a "
       "strict prompt / chosen / rejected data schema with de-duplication and length filtering.")
para_tech("Tech: PyTorch, TRL (SFT/DPO), QLoRA/NF4, Hugging Face Transformers, FastAPI, React, SQLite.")

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(2)
p.paragraph_format.space_after = Pt(1)
add_hyperlink(p, "https://github.com/preetdhanani/MLOps", "End-to-End MLOps Pipeline with CI/CD", size=10, bold=True, color=INK)
bullet("Built a modular, YAML-configured pipeline (ingestion, schema validation, transformation, training, "
       "evaluation) with MLflow experiment tracking on DagsHub, a Flask inference UI, a Dockerfile and "
       "GitHub Actions CI/CD.")
para_tech("Tech: Python, MLflow, DagsHub, Flask, Docker, GitHub Actions.")

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(2)
p.paragraph_format.space_after = Pt(1)
add_hyperlink(p, "https://github.com/preetdhanani/SmartDiet-AI-Personalized-Diet-Recommendation-System-Full-stack-project", "SmartDiet AI: ML Classifier + LLM Meal Planner (team project)", size=10, bold=True, color=INK)
bullet("Contributed to a two-stage system (ML diet-type classifier feeding an LLM meal planner via Groq and "
       "Gemini APIs) with a pytest suite and a src/ package structure.")
bullet("Identified and documented near-deterministic label leakage in a public health dataset that produced "
       "perfect classifier scores, and reported realistic baselines (70-85%) instead of the inflated metric.")
para_tech("Tech: Python, scikit-learn, XGBoost, pytest, Groq and Gemini APIs.")

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(2)
p.paragraph_format.space_after = Pt(1)
add_hyperlink(p, "https://github.com/preetdhanani/AskToYaana-Fullstack-personal-project", "AskToYaana: Deployed AI Recommendation App", size=10, bold=True, color=INK)
bullet("Built and deployed a full-stack LLM-powered skincare recommendation app (Django, LLaMA 3.3 served "
       "via Groq, LSTM intent classifier), publicly reachable on Render.")
para_tech("Tech: Python, Django, LLaMA 3.3, Groq, LSTM, PostgreSQL.")

# ---------- Certifications ----------
heading("Certifications")
certs = [
    ("AWS Certified AI Practitioner", "Amazon Web Services", "Nov 2024 (valid through Nov 2027)",
     "https://www.credly.com/badges/74e3998c-163e-4efd-9c12-6f84962c7982/public_url"),
    ("Build enterprise-grade tool ecosystems with MCP and Microsoft Foundry", "Microsoft", "Oct 2026",
     "https://learn.microsoft.com/api/achievements/share/en-in/PritDhanani-4495/4CPLVVMK?sharingId=F6471CBD9EADA7FE"),
    ("Implement advanced multi-agent orchestration patterns in Microsoft Foundry", "Microsoft", "Oct 2026",
     "https://learn.microsoft.com/api/achievements/share/en-us/PritDhanani-4495/EGQSVDAP?sharingId=F6471CBD9EADA7FE"),
    ("Implement CI/CD pipelines for multi-agent systems with GitHub Actions", "Microsoft", "Oct 2026",
     "https://learn.microsoft.com/api/achievements/share/en-us/PritDhanani-4495/Y4XQ3SLR?sharingId=F6471CBD9EADA7FE"),
    ("AZ-400: Development for Enterprise DevOps", "Microsoft", "Oct 2026",
     "https://learn.microsoft.com/api/achievements/share/en-in/PritDhanani-4495/U79YGJN3?sharingId=F6471CBD9EADA7FE"),
    ("Monitoring Production Agents", "LangChain Academy", "Oct 2026",
     "https://academy.langchain.com/certificates/3xcmtoeazf"),
    ("Introduction to Deep Agents", "LangChain Academy", "Oct 2026",
     "https://academy.langchain.com/certificates/j8e8eorymt"),
    ("Claude Academy: Introduction to Model Context Protocol", "Anthropic", "Nov 2026",
     "https://academy.claude.com/verify/eae016968fd67ab925a296ffba68b662"),
    ("Claude Academy: Building effective human-agent teams (beta)", "Anthropic", "Nov 2026",
     "https://academy.claude.com/verify/b162037f5d4fb9ff553e5e499938496c"),
    ("EU AI Act Technical Compliance - Certificate of Completion", "Veritome Academy", "Dec 2026",
     "https://academy.veritome.eu/certificate/CERT-AILIT-2026-1208-3KCTEX8G"),
    ("EU AI Act for Financial Services: AI-literacy obligation (Regulation (EU) 2024/1689, Art. 4)", "Veritome Academy", "Dec 2026",
     "https://academy.veritome.eu/certificate/CERT-AILIT-2026-1208-J6ZWTTPW"),
]
for name, issuer, date, url in certs:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    add_hyperlink(p, url, name, size=9, bold=False)
    r = p.add_run(f"  -  {issuer}, {date}")
    r.font.size = Pt(8.5)
    r.font.color.rgb = MUTED

# ---------- Achievements ----------
heading("Achievements")
bullet("ML Hackathon 2.0 - 2nd Place (2023). Awarded second place in a machine learning hackathon.")
bullet("MYSY Scholarship (2019 - 2023). Scholarship for outstanding academic progress during B.E. studies.")

# ---------- Research ----------
heading("Research & Academic Work")
bullet("Conducted a systematic review of Knowledge Graph Embeddings (KGE), evaluating neural and "
       "hyperbolic models (KG-BERT, HypHKGE) to identify performance benchmarks for semantic search.")
bullet("Implemented the Auto-Encoding Variational Bayes (AEVB) algorithm from the original paper as a "
       "PyTorch variational autoencoder prototype with 95% reconstruction accuracy.")
bullet("Analysed edge AI architectures at the Siemens Amberg Plant, proposing LLM-integrated factory "
       "workflows to optimise its 75% manufacturing automation.")

# ---------- Tools ----------
heading("Tools & Platforms")
para("PyTorch · TRL · Pydantic · JSON Schema · BM25 · sentence-transformers · MLflow · PostgreSQL · SQL · "
     "Ollama · Groq · Gemini API · AWS Bedrock · Azure OpenAI · Streamlit · Django · Flask · React · "
     "scikit-learn · CUDA · pytest · GitHub Actions · Docker", size=9.5)

# ---------- Languages & Availability ----------
heading("Languages & Availability")
para("German - CEFR B2  ·  English - Fluent  ·  Hindi - Native  ·  Gujarati - Native", size=9.5)
para("Open to working student roles and a Master's thesis (agentic AI). Immediately. Remote within Germany or on-site in Bavaria.", size=9)

import os
out = os.path.join(os.path.dirname(__file__), "Prit_Dhanani_CV.docx")
doc.save(out)
print("saved", out)
