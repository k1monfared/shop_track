# Receipt/Spending Tracking Application - Open Source Solutions Research Report

**Date:** 2026-01-27
**Research Focus:** Open source solutions for receipt tracking, expense management, and bank integration

---

## Executive Summary

This report evaluates existing open source solutions for building a comprehensive receipt/spending tracking application. The research reveals that **no single open source solution currently provides all required features**, particularly the combination of advanced receipt OCR with item-level extraction AND bank integration with smart transaction matching. However, several promising projects exist that could be combined or extended.

### Key Finding
**Recommendation: Hybrid approach** - Use existing open source components (OCR engines, bank sync APIs) while building custom integration layer and receipt-to-transaction matching logic.

---

## Complete Solutions Analysis

### 1. Receipt Wrangler
- **GitHub:** https://github.com/Receipt-Wrangler/receipt-wrangler
- **Stars:** ~163 (main repository)
- **Status:** Maintenance mode (as of May 2025)
- **License:** AGPL-3.0

#### Features Coverage
| Requirement | Status |
|------------|--------|
| Receipt OCR/scanning | ✅ Full support with AI/LLM |
| Multiple input methods | ✅ Email, web app, mobile |
| Central database | ✅ Yes |
| Bank integration | ❌ Not mentioned |
| Deduplication | ❌ Not mentioned |
| Transaction matching | ❌ Not mentioned |

#### Technology Stack
- Backend: Go (API)
- Frontend: TypeScript/React
- Mobile: React Native
- Desktop: Electron
- OCR: AI/LLM-based (specific provider not disclosed)

#### Strengths
- Self-hosted solution
- Multi-platform (web, mobile, desktop)
- Collaborative expense tracking
- Active OCR/AI features

#### Limitations
- **No bank integration**
- Project in maintenance mode (limited future development)
- No automatic transaction matching
- Missing deduplication features

---

### 2. Firefly III
- **GitHub:** https://github.com/firefly-iii/firefly-iii
- **Stars:** ~22,100
- **Status:** Actively maintained (2024-2026)
- **License:** AGPL-3.0

#### Features Coverage
| Requirement | Status |
|------------|--------|
| Receipt OCR/scanning | ❌ Not built-in |
| Multiple input methods | ✅ CSV, QIF, OFX, QFX, CAMT.053 |
| Central database | ✅ MySQL/PostgreSQL |
| Bank integration | ⚠️ Via SimpleFIN/GoCardless |
| Deduplication | ⚠️ Basic duplicate detection |
| Transaction matching | ❌ Manual only |

#### Technology Stack
- Backend: PHP (Laravel framework)
- Frontend: Vue.js
- Database: MySQL/PostgreSQL
- Deployment: Docker, Kubernetes
- Bank Sync: SimpleFIN (US/CA), GoCardless (EU/UK)

#### Strengths
- Highly mature and actively maintained
- Strong budgeting and financial tracking features
- Excellent bank import capabilities
- Large community and ecosystem
- Multi-currency support

#### Limitations
- **No receipt OCR** (would need separate solution)
- **No automatic receipt-to-transaction matching**
- Focus is on general personal finance, not receipt tracking
- Manual receipt attachment only

---

### 3. Actual Budget
- **GitHub:** https://github.com/actualbudget/actual
- **Stars:** ~24,500
- **Status:** Actively maintained (2024-2026)
- **License:** MIT

#### Features Coverage
| Requirement | Status |
|------------|--------|
| Receipt OCR/scanning | ❌ Not available |
| Multiple input methods | ✅ QIF, OFX, QFX, CAMT.053, CSV |
| Central database | ✅ SQLite with sync |
| Bank integration | ✅ SimpleFIN, GoCardless, Plaid (community) |
| Deduplication | ⚠️ Basic import detection |
| Transaction matching | ❌ Manual only |

#### Technology Stack
- Backend: Node.js
- Frontend: React
- Database: SQLite (local-first)
- Sync: Optional encrypted sync server
- Bank APIs: SimpleFIN, GoCardless

#### Strengths
- Local-first architecture (privacy-focused)
- Strong envelope budgeting features
- Active community development
- Multiple bank sync options (including community Plaid integration)
- End-to-end encryption option

#### Limitations
- **No receipt OCR whatsoever**
- **No receipt management features**
- Manual bank sync (not automatic)
- Focused on budgeting, not expense tracking with receipts

---

### 4. Maybe Finance
- **GitHub:** https://github.com/maybe-finance/maybe
- **Stars:** ~45,000+
- **Status:** No longer actively maintained (abandoned mid-2023, community forks exist)
- **License:** AGPLv3

#### Features Coverage
| Requirement | Status |
|------------|--------|
| Receipt OCR/scanning | ❌ Not available |
| Multiple input methods | ⚠️ Bank import focus |
| Central database | ✅ PostgreSQL |
| Bank integration | ✅ Built-in (original version) |
| Deduplication | ⚠️ Unknown |
| Transaction matching | ❌ Not applicable |

#### Technology Stack
- Backend: Ruby on Rails
- Frontend: Turbo/Hotwire
- Database: PostgreSQL

#### Strengths
- Originally a full-featured wealth management app
- High GitHub popularity (45k+ stars)
- Self-hostable
- Included "Ask an Advisor" feature

#### Limitations
- **Original project abandoned** (~$1M spent, business failed)
- **No receipt functionality**
- Community forks may have varying quality
- Focus was on wealth management, not expense tracking

---

### 5. Budget Lens
- **GitHub:** https://github.com/1oannis/budget-lens
- **Stars:** Unknown (smaller project)
- **Status:** Active development
- **License:** Open source

#### Features Coverage
| Requirement | Status |
|------------|--------|
| Receipt OCR/scanning | ✅ AI-powered with OpenAI |
| Multiple input methods | ✅ Photo upload |
| Central database | ✅ PostgreSQL |
| Bank integration | ❌ Not mentioned |
| Deduplication | ❌ Not mentioned |
| Transaction matching | ❌ Not mentioned |

#### Technology Stack
- Backend: Django (Python)
- Database: PostgreSQL
- AI: OpenAI API for receipt scanning

#### Strengths
- Self-hosted solution
- AI receipt scanning that "immediately adds to expenses"
- Multi-language and multi-currency support
- Simple dashboard for expense overview

#### Limitations
- **No bank integration**
- **No transaction matching**
- Smaller community/project
- Limited documentation available
- Dependent on OpenAI API (cost + privacy concerns)

---

### 6. Paisa Personal Finance Manager
- **GitHub:** https://github.com/ananthakumaran/paisa
- **Stars:** Unknown
- **Status:** Active development
- **License:** Open source

#### Features Coverage
| Requirement | Status |
|------------|--------|
| Receipt OCR/scanning | ❌ Not available |
| Multiple input methods | ✅ CSV, Excel, PDF imports |
| Central database | ✅ Plain text (Ledger format) |
| Bank integration | ⚠️ CSV import from banks |
| Deduplication | ❌ Not mentioned |
| Transaction matching | ❌ Not applicable |

#### Technology Stack
- Based on Ledger double-entry accounting
- Plain text storage (version controllable)
- Interactive "sheet" calculator

#### Strengths
- Privacy-first (data never leaves system)
- Flexible import system
- Investment tracking (mutual funds, stocks, NPS)
- Budget management and goal planning
- Retirement planning features
- Plain text storage (git-friendly)

#### Limitations
- **No receipt OCR**
- **No automatic bank sync**
- Manual CSV imports only
- Steeper learning curve (ledger-based)
- More suited for financial planning than receipt tracking

---

## Partial Solutions - Receipt OCR Components

### 1. bhimrazy/receipt-ocr
- **GitHub:** https://github.com/bhimrazy/receipt-ocr
- **Stars:** Unknown
- **Technology:** Tesseract OCR + FastAPI + LLM integration

**What it provides:**
- Efficient OCR engine for receipt image processing
- Extracts structured data: merchant name, date, line items, quantities, prices
- FastAPI application with LLM abstractions
- Ready-to-integrate API

**Use case:** Could be integrated into any finance app as receipt scanning module

---

### 2. lisstasy/Receipt_Scanner
- **GitHub:** https://github.com/lisstasy/Receipt_Scanner
- **Technology:** PaddleOCR + GPT-3.5-turbo + Plotly + Gradio

**What it provides:**
- Advanced receipt OCR and analysis
- Interactive visualizations
- Expense analysis capabilities
- Gradio UI for testing

**Use case:** Strong candidate for receipt OCR component with analytics

---

### 3. JustCabaret/AIReceiptParser
- **GitHub:** https://github.com/JustCabaret/AIReceiptParser
- **Technology:** Tesseract OCR + GPT-4

**What it provides:**
- AI-powered receipt data extraction
- Structured data output
- Automated expense tracking foundation
- Focus on simplifying data entry

**Use case:** Good starting point for AI-based receipt parsing

---

### 4. klippa-app/receipt-ocr
- **GitHub:** https://github.com/klippa-app/receipt-ocr
- **Technology:** DocHorizon OCR API integration

**What it provides:**
- Commercial-grade OCR integration
- Sample Python scripts
- Receipt information extraction

**Use case:** If commercial OCR API is acceptable

---

## Bank Integration Components

### 1. Plaid Pattern
- **GitHub:** https://github.com/plaid/pattern
- **Provider:** Official Plaid example
- **Coverage:** US and some international banks

**What it provides:**
- End-to-end Plaid integration example
- Item creation and transaction fetching
- Reference implementation for personal finance apps
- Production-ready patterns

**Limitations:**
- Plaid is commercial (pricing after free tier)
- US-focused (though expanding internationally)

---

### 2. SimpleFIN
- **Coverage:** US and Canadian banks
- **Used by:** Actual Budget, Firefly III

**What it provides:**
- Bank transaction sync API
- Used by major open source finance apps
- Privacy-focused alternative to Plaid

**Limitations:**
- Paid service (subscription-based)
- Smaller bank coverage than Plaid

---

### 3. GoCardless
- **Coverage:** EU and UK banks
- **Used by:** Actual Budget, Firefly III

**What it provides:**
- Open banking API for European banks
- PSD2 compliance
- Integration with major open source apps

**Limitations:**
- EU/UK only
- Commercial service

---

### 4. Community Plaid Integrations
- **infiniteluke/actualplaid:** https://github.com/infiniteluke/actualplaid
- Unofficial Plaid support for Actual Budget
- Community-maintained
- Example of how to integrate Plaid into existing apps

---

## Deduplication & Matching Solutions

### Commercial Reference (not open source, but shows what's possible)
- Microsoft Dynamics 365: Auto-matches receipts to transactions
- Expensify: Automatic receipt merging and coding
- Qashio: AI-based receipt matching

### Open Source Libraries

#### 1. Dedupe.io
- **GitHub:** https://github.com/dedupeio/dedupe
- **License:** MIT

**What it provides:**
- Python library for fuzzy matching
- Machine learning-based deduplication
- Record linkage and entity resolution
- Can match records without unique IDs

**Use case for receipts:**
- Match receipt data to bank transactions
- Handle variations in merchant names
- Detect duplicate receipt entries
- Fuzzy date matching (handles 1-2 day delays)

---

#### 2. Python Record Linkage Toolkit
**What it provides:**
- Tools for record linkage between data sources
- Statistical blocking techniques
- Similarity measures for matching

**Use case:** Could match receipts to transactions based on amount, date range, merchant name similarity

---

#### 3. FuzzyWuzzy / RapidFuzz
**What it provides:**
- String matching libraries
- Levenshtein distance calculations
- Fast fuzzy matching

**Use case:** Match merchant names between receipts and bank transactions (e.g., "Walmart Store #1234" ↔ "WAL-MART SUPERCENTER")

---

## OCR Technology Comparison

### Open Source OCR Engines

| Engine | Accuracy (Receipts) | Speed | Resource Usage | Languages | Best For |
|--------|-------------------|-------|----------------|-----------|----------|
| **Tesseract** | Poor-Fair | Moderate | Low (CPU) | 100+ | Simple documents, not receipts |
| **PaddleOCR** | Good-Very Good | Fast (GPU) | Low-Medium | 80+ (EN/CN focus) | Receipts, fast processing |
| **RapidOCR** | Good | Fast | Very Low | Many | Low-resource environments |
| **EasyOCR** | Good | Moderate | Medium | 80+ | General purpose |

### Commercial OCR APIs (for comparison)

| Service | Accuracy (Receipts) | Cost | Best Feature |
|---------|-------------------|------|--------------|
| **Google Cloud Vision** | Excellent (98%) | $1.50/1000 pages (after 1000 free/month) | Best overall accuracy |
| **Azure Document Intelligence** | Excellent | Similar to Google | Pre-built receipt model |
| **AWS Textract** | Excellent | Pay per page | Table/form extraction |

### Recommendation for Receipt OCR
1. **For self-hosted/open source:** PaddleOCR + GPT-4/Claude for intelligent parsing
2. **For best accuracy:** Google Cloud Vision API (1000 free pages/month covers many users)
3. **For cost-effectiveness:** PaddleOCR + free LLM (e.g., local Llama model)

---

## Common Technology Stacks Found

### Backend Frameworks
- **Django + Python** (Budget Lens, many smaller projects)
  - Pros: Rapid development, excellent ORM, large ecosystem
  - Cons: Can be heavy for simple APIs

- **FastAPI + Python** (receipt-ocr projects)
  - Pros: Modern, fast, great for ML integration, auto API docs
  - Cons: Newer ecosystem

- **Laravel + PHP** (Firefly III)
  - Pros: Mature, excellent for CRUD apps, great ORM
  - Cons: PHP ecosystem

- **Ruby on Rails** (Maybe Finance)
  - Pros: Rapid development, convention over configuration
  - Cons: Performance, less popular for new projects

- **Node.js + Express/Fastify** (Actual Budget)
  - Pros: JavaScript everywhere, async I/O, large ecosystem
  - Cons: Callback complexity, less structure

### Frontend Frameworks
- **React** (Most popular: Actual Budget, Receipt Wrangler, many others)
- **Vue.js** (Firefly III)
- **Next.js** (Modern choice for full-stack apps, many 2024-2025 projects)
- **Turbo/Hotwire** (Maybe Finance - server-rendered)

### Databases
- **PostgreSQL** (Most common for self-hosted: Firefly III, Budget Lens, Maybe Finance)
- **SQLite** (Actual Budget - local-first approach)
- **MySQL** (Alternative for Firefly III)

### Mobile Approaches
- **React Native** (Receipt Wrangler)
- **Flutter** (Firefly Mobile)
- **Progressive Web App** (Many projects)

---

## Gap Analysis

### What's Missing from Open Source Solutions

| Feature | Available Open Source | Quality/Maturity | Gap |
|---------|---------------------|------------------|-----|
| Receipt OCR | ✅ Multiple options | Good | Need LLM integration for item extraction |
| Bank Integration | ✅ Via SimpleFIN/GoCardless/Plaid | Good | Commercial APIs required |
| CSV/Excel Import | ✅ Common | Excellent | None |
| Email Receipt Import | ⚠️ Limited | Fair | Need email parsing + forwarding logic |
| Central Database | ✅ All solutions | Excellent | None |
| **Automatic Deduplication** | ❌ **Missing** | **Poor** | **Need custom logic** |
| **Receipt-Transaction Matching** | ❌ **Missing** | **None** | **Need custom ML/fuzzy matching** |
| 1-2 Day Delay Handling | ❌ Missing | None | Need custom date range logic |

### Critical Missing Components
1. **Smart receipt-to-transaction matching algorithm**
   - No open source solution found
   - Would need to build using:
     - Fuzzy string matching (FuzzyWuzzy/RapidFuzz)
     - Amount matching with tolerance
     - Date range matching (±2 days)
     - Machine learning for improving matches (Dedupe.io)

2. **Intelligent deduplication**
   - Basic duplicate detection exists
   - Need sophisticated logic:
     - Same receipt uploaded multiple times
     - Same transaction from bank AND receipt
     - Near-duplicate transactions (partial refunds, etc.)

3. **Email receipt parsing**
   - Receipt Wrangler has email upload
   - Need automated email forwarding + parsing:
     - Extract PDF/image attachments
     - Parse structured email receipts (Amazon, etc.)
     - Forward to appropriate inbox

---

## Architecture Recommendations

### Option 1: Extend Existing Solution ⭐ **RECOMMENDED**
**Base:** Firefly III or Actual Budget
**Add:** Receipt OCR module + Matching engine

**Approach:**
1. Use Firefly III for bank sync and transaction management
2. Build separate receipt scanning microservice using PaddleOCR + LLM
3. Create matching engine using Dedupe.io
4. Integrate via Firefly III API

**Pros:**
- Leverage mature bank integration
- Large existing community
- Proven transaction management
- Focus development on unique features (OCR + matching)

**Cons:**
- Need to work within existing architecture
- May require forking if major changes needed

**Estimated Effort:** 3-6 months for MVP

---

### Option 2: Build from Scratch with Components
**Approach:** Microservices architecture

**Components:**
1. **Core App:** Next.js + FastAPI
2. **OCR Service:** PaddleOCR + Claude/GPT-4 API
3. **Bank Sync:** Plaid/SimpleFIN integration
4. **Matching Engine:** Python service with Dedupe.io
5. **Database:** PostgreSQL
6. **Mobile:** React Native or PWA

**Pros:**
- Full control over architecture
- Optimized for specific use case
- Modern tech stack
- Can monetize if desired

**Cons:**
- Longer development time
- Need to build everything
- More maintenance burden
- Smaller initial community

**Estimated Effort:** 9-12 months for MVP

---

### Option 3: Combine Multiple Projects
**Approach:** Orchestrate existing solutions

**Components:**
1. **Receipt Management:** Receipt Wrangler (fork)
2. **Finance Backend:** Firefly III
3. **Custom Middleware:** Matching + sync logic
4. **Deduplication:** Custom service with Dedupe.io

**Pros:**
- Fastest to working prototype
- Leverage multiple mature projects
- Can swap components

**Cons:**
- Complex architecture
- Integration challenges
- Multiple maintenance points
- Potential version conflicts

**Estimated Effort:** 6-9 months for MVP

---

## Recommended Tech Stack for Building

If building from scratch or extending significantly:

### Backend
```
- Language: Python 3.11+
- API Framework: FastAPI (async, modern, great for ML integration)
- ORM: SQLAlchemy 2.0
- Database: PostgreSQL 15+
- Task Queue: Celery + Redis (for async OCR processing)
```

### Frontend
```
- Framework: Next.js 14+ (React)
- State Management: Zustand or TanStack Query
- UI Components: shadcn/ui + Tailwind CSS
- Mobile: PWA first, React Native if needed
```

### OCR/AI Stack
```
- OCR Engine: PaddleOCR (open source) OR Google Cloud Vision (best accuracy)
- LLM Integration:
  - Option 1: Claude API (best for extraction)
  - Option 2: GPT-4 Vision (image + text)
  - Option 3: Local Llama model (privacy, cost)
```

### Bank Integration
```
- Primary: Plaid (best coverage, official SDKs)
- Alternative: SimpleFIN (privacy-focused, open source friendly)
- EU Support: GoCardless
```

### Matching/Deduplication
```
- Fuzzy Matching: RapidFuzz
- ML Matching: Dedupe.io
- Custom algorithms for receipt-transaction matching
```

### Infrastructure
```
- Deployment: Docker + Docker Compose
- Production: Kubernetes or Railway/Render
- Storage: S3-compatible (MinIO for self-hosted)
- Cache: Redis
```

---

## Cost Considerations

### Open Source Self-Hosted
- **Infrastructure:** $10-50/month (VPS + storage)
- **OCR:** Free (PaddleOCR) to $0 with Google Cloud free tier
- **Bank Sync:** $15-30/month (SimpleFIN per institution)
- **Development Time:** Significant (6-12 months)

### Using Commercial APIs
- **Plaid:** Free tier, then $0.25-1 per item/month
- **Google Cloud Vision:** 1000 pages free/month, then $1.50/1000
- **OpenAI/Claude:** ~$0.01-0.03 per receipt processing
- **Hosting:** Similar to open source

### Hybrid Approach (Recommended)
- **Base:** Open source (Firefly III/Actual Budget) - Free
- **OCR:** Google Cloud Vision free tier or PaddleOCR - Free to $10/month
- **Bank Sync:** SimpleFIN - $15-30/month
- **LLM:** Claude API for extraction - $5-20/month depending on volume
- **Hosting:** $10-30/month
- **Total:** $30-90/month + development time

---

## Recommendations Summary

### For Quick POC (1-2 months)
1. Use **Receipt Wrangler** for receipt scanning
2. Use **Actual Budget** for bank sync and transaction management
3. Build simple matching script using FuzzyWuzzy
4. Manual verification of matches

**Result:** Working prototype to validate concept

---

### For Production MVP (6-9 months)
1. **Fork Firefly III** as base (bank sync, transaction management)
2. **Build receipt OCR service:**
   - PaddleOCR for extraction
   - Claude API for intelligent parsing
   - FastAPI backend
3. **Build matching engine:**
   - Use Dedupe.io library
   - Custom fuzzy matching rules
   - Machine learning to improve over time
4. **Integration layer:**
   - Connect OCR service to Firefly III via API
   - Background jobs for matching
   - User review/approval interface

**Result:** Production-ready app with unique features

---

### For Self-Hosted Solution (3-6 months)
1. Start with **Actual Budget** (local-first, privacy-focused)
2. Add receipt OCR module as separate microservice
3. Use open source OCR (PaddleOCR) + local LLM (Llama)
4. Build simple matching based on amount + date range
5. Package everything as Docker Compose

**Result:** Fully self-hosted, privacy-respecting solution

---

## Key Findings & Insights

### 1. No Complete Solution Exists
- Receipt OCR tools don't have bank integration
- Finance apps don't have sophisticated receipt OCR
- **Nobody has automated receipt-transaction matching**

### 2. The Matching Problem is Unsolved
This is the hardest and most valuable feature. Challenges:
- Merchant name variations ("AMZN Mktp US*1A2B3C" vs "Amazon.com")
- Timing delays (1-2 days between receipt and transaction)
- Amount variations (tips added after, foreign currency conversion)
- Split transactions (one receipt, multiple payments)
- Partial refunds and adjustments

### 3. Open Source OCR is Good Enough
- PaddleOCR performs well for receipts
- LLM integration dramatically improves extraction
- Commercial APIs (Google Vision) are better but not required

### 4. Bank Integration Requires Commercial Services
- No truly open source bank sync available
- SimpleFIN and GoCardless are most open source-friendly
- Plaid has best coverage but higher cost

### 5. Technology Stack is Converging
- **Backend:** Python (FastAPI/Django) or Node.js
- **Frontend:** React/Next.js dominates
- **Database:** PostgreSQL standard
- **Deployment:** Docker everywhere

---

## Next Steps

### Immediate Actions (Week 1-2)
1. **Test Receipt Wrangler**
   - Deploy locally
   - Test OCR quality
   - Evaluate UI/UX
   - Check API capabilities

2. **Test Firefly III or Actual Budget**
   - Set up with real bank account (SimpleFIN trial)
   - Test transaction import
   - Evaluate API for extending

3. **POC Receipt Matching**
   - Export transactions from bank
   - Scan 10-20 receipts
   - Write Python script to match using FuzzyWuzzy
   - Measure accuracy

### Short Term (Month 1-2)
1. **Decide Architecture:**
   - Extend existing vs. build from scratch
   - Microservices vs. monolith
   - Self-hosted vs. cloud-first

2. **Build OCR POC:**
   - Set up PaddleOCR
   - Integrate LLM (Claude/GPT-4)
   - Test on 50-100 real receipts
   - Measure extraction accuracy

3. **Design Matching Algorithm:**
   - Research Dedupe.io
   - Design fuzzy matching rules
   - Plan ML training pipeline
   - Define confidence scoring

### Medium Term (Month 3-6)
1. Build MVP with core features
2. Test with real users (10-20 people)
3. Iterate on matching accuracy
4. Improve UI/UX based on feedback

---

## Additional Resources

### Learning Resources
- **Dedupe.io Documentation:** https://docs.dedupe.io/
- **PaddleOCR GitHub:** https://github.com/PaddlePaddle/PaddleOCR
- **Plaid Quickstart:** https://github.com/plaid/pattern
- **Firefly III API Docs:** https://docs.firefly-iii.org/

### Similar Commercial Products (for inspiration)
- Expensify - Industry leader
- Wave - Free, simpler alternative
- Dext (formerly Receipt Bank) - Receipt-focused
- Keeper Tax - Receipt scanning + tax prep

### Communities
- r/selfhosted - Reddit community for self-hosted apps
- r/personalfinance - User perspective on finance apps
- Firefly III forums - Active community
- Actual Budget Discord - Growing community

---

## Sources

### Complete Solutions
- [Receipt Wrangler GitHub](https://github.com/Receipt-Wrangler)
- [Firefly III GitHub](https://github.com/firefly-iii/firefly-iii)
- [Firefly III Official Site](https://firefly-iii.org/)
- [Actual Budget GitHub](https://github.com/actualbudget/actual)
- [Actual Budget Official Site](https://actualbudget.org/)
- [Maybe Finance GitHub](https://github.com/maybe-finance/maybe)
- [Budget Lens GitHub](https://github.com/1oannis/budget-lens)
- [Paisa GitHub](https://github.com/ananthakumaran/paisa)
- [Financial Freedom GitHub](https://github.com/serversideup/financial-freedom)

### OCR Projects
- [bhimrazy/receipt-ocr](https://github.com/bhimrazy/receipt-ocr)
- [lisstasy/Receipt_Scanner](https://github.com/lisstasy/Receipt_Scanner)
- [klippa-app/receipt-ocr](https://github.com/klippa-app/receipt-ocr)
- [JustCabaret/AIReceiptParser](https://github.com/JustCabaret/AIReceiptParser)
- [HelgeSverre/receipt-scanner](https://github.com/HelgeSverre/receipt-scanner)
- [VictorAtPL/awesome-receipt-data-extraction](https://github.com/VictorAtPL/awesome-receipt-data-extraction)

### Bank Integration
- [Plaid Pattern GitHub](https://github.com/plaid/pattern)
- [infiniteluke/actualplaid](https://github.com/infiniteluke/actualplaid)
- [Actual Budget Bank Sync Docs](https://actualbudget.org/docs/advanced/bank-sync/)
- [Firefly III Data Providers](https://docs.firefly-iii.org/how-to/data-importer/import/third-party-providers/)

### Deduplication Libraries
- [Dedupe.io GitHub](https://github.com/dedupeio/dedupe)
- [Data Matching Software List](https://github.com/J535D165/data-matching-software)
- [Dedupe.io Documentation](https://docs.dedupe.io/)

### Technology Comparisons
- [DeepSeek OCR vs Others Comparison](https://skywork.ai/blog/deepseek-ocr-vs-google-azure-abbyy-tesseract-paddleocr-comparison-2025/)
- [PaddleOCR vs Tesseract Analysis](https://www.koncile.ai/en/ressources/paddleocr-analyse-avantages-alternatives-open-source)
- [OCR Accuracy Benchmark 2026](https://research.aimultiple.com/ocr-accuracy/)
- [Top Open Source OCR Models](https://modal.com/blog/8-top-open-source-ocr-models-compared)

### Architecture & Best Practices
- [Microservices Guide](https://opensource.com/article/19/11/microservices-cheat-sheet)
- [Awesome Microservices](https://github.com/mfornos/awesome-microservices)
- [Open Source Alternatives](https://openalternative.co/alternatives/mint)

### Articles & Discussions
- [Receipt Wrangler on Self-Hosted World](https://selfhostedworld.com/software/receipt-wrangler/)
- [Smart Receipts on OpenSource.com](https://opensource.com/article/17/5/simplify-expense-reports-smart-receipts)
- [Budget Board: Open Source Finance App](https://opensourcedaily.blog/budget-board-open-source-finance-app-alternative-to-mint)
- [Personal Finance Management with Django & Plaid](https://dev.to/earthcomfy/personal-finance-management-app-with-django-htmx-alpine-tailwind-and-plaid-2bl0)

---

## Conclusion

The open source ecosystem provides **strong components but no complete solution** for a receipt tracking app with bank integration and smart matching. The most promising approach is to:

1. **Extend an existing finance app** (Firefly III or Actual Budget) with bank integration already working
2. **Add a receipt OCR microservice** using PaddleOCR + LLM
3. **Build custom matching logic** using Dedupe.io and fuzzy matching libraries
4. **Focus development effort** on the unique value: automated receipt-to-transaction matching

This hybrid approach leverages mature open source components while building the missing pieces that provide the most user value. The matching algorithm is the key differentiator - no open source or even commercial solution does this particularly well, presenting an opportunity for innovation.

**Estimated timeline for production MVP:** 6-9 months with one full-time developer, focusing on the approach recommended above.
