# Legal Risk Assessment for Scraping Activities

**Context**: Internal scraping for sloop-almanac (no CLA/DCO needed since it's our data collection)

---

## Risk Scale (1-5)
- **5** = Safest (factual data, explicit permission, public APIs)
- **4** = Low risk (public display, industry practice)
- **3** = Medium (ToS gray area, needs rate limiting)
- **2** = Higher risk (ToS may prohibit, need careful approach)
- **1** = Highest risk (clearly prohibited, legal exposure)

---

## Category-by-Category Analysis

### ✅ Legal=5 (Safest)

#### **Models** (HF API, Git repos)
**Sources**: Hugging Face API, GitHub model repos, official releases
**Why safe**:
- Hugging Face API is public, documented, rate-limited
- Model cards are intended for sharing (Apache-2.0, CC BY)
- Factual data: context window, license type (not copyrightable)

**Best practices**:
- Use official APIs where available
- Respect rate limits (1 req/sec)
- Attribute source (`source_url` field)

---

#### **Benchmarks & Evals** (Public leaderboards)
**Sources**:
- Hugging Face Open LLM Leaderboard (public display)
- Papers with Code (CC BY-SA)
- Research papers (arXiv, academic)

**Why safe**:
- Leaderboard data displayed publicly for sharing
- Academic benchmarks encourage reproduction
- Scores are factual (not creative expression)

**Best practices**:
- Link to original leaderboard
- Include date/version of data
- Cite methodology papers

---

#### **Formats** (Technical specs)
**Sources**: GitHub repos (GGUF, SafeTensors), documentation
**Why safe**:
- Technical specifications (not copyrightable)
- Open-source format definitions (MIT/Apache)
- Community-maintained standards

**Best practices**:
- Link to authoritative spec repo
- Attribute format creators

---

#### **Datasets** (Metadata catalogs)
**Sources**: Common Crawl index, arXiv metadata, dataset registries
**Why safe**:
- Metadata (not the data itself)
- Common Crawl is public domain
- arXiv metadata is CC0
- We're cataloging, not redistributing

**Best practices**:
- Link to original source, don't mirror large files
- Use official APIs (arXiv OAI-PMH)

---

#### **Families/Tokenizers/Dictionaries/Software** (Technical facts)
**Why safe**:
- Architecture names are factual (LLM, SSM, Mamba)
- Algorithm descriptions (BPE, SentencePiece)
- Version numbers, compatibility matrices
- Factual information is not copyrightable

**Best practices**:
- Cite original papers
- Link to implementations

---

#### **Challenges/Papers/Wiki** (Academic/public)
**Why safe**:
- ARC, MATH are public benchmarks (MIT/Apache)
- arXiv papers are publicly shared
- Glossary terms are factual definitions

**Best practices**:
- Follow academic citation norms
- Link to original publications

---

### ⚠️ Legal=4 (Low Risk)

#### **Providers** (Company info)
**Sources**: Company websites, public docs, press releases
**Why mostly safe**:
- Company facts (founding date, location) not copyrightable
- Public pricing pages intended for customers
- Press releases are for distribution

**Gray areas**:
- Marketing copy (copyrighted, paraphrase instead)
- Logo usage (trademark, link instead of copy)

**Best practices**:
- Factual summaries only (no copy-paste)
- Link to official pages
- Respect robots.txt

---

#### **Leaderboards** (LMSYS Chatbot Arena)
**Sources**: LMSYS Chatbot Arena public display
**Why mostly safe**:
- Data displayed publicly for community
- Academic research project (UC Berkeley)
- Elo scores are factual/statistical

**Gray areas**:
- Bulk scraping vs. manual lookup
- No explicit API (screen scraping)

**Best practices**:
- Rate limit aggressively (1 req/10sec)
- Attribute prominently
- Consider asking permission

---

#### **Fine-tuners/Agents/CLIs/Tooling** (OSS repos)
**Why mostly safe**:
- GitHub repos are public
- Metadata scraping is common (libraries.io, npm)
- License info is factual

**Gray areas**:
- Some repos may have anti-scraping policies

**Best practices**:
- Use GitHub API (not screen scraping)
- Respect rate limits
- Link to repos, don't redistribute code

---

#### **Data Centers** (Public facility info)
**Why mostly safe**:
- Physical locations are factual
- Many data centers publish specs (PUE, regions)

**Gray areas**:
- Some operators keep locations secret (security)

**Best practices**:
- Only public/announced facilities
- Cross-reference multiple sources

---

### ⚠️ Legal=3 (Medium Risk)

#### **Hosts** (Service catalogs)
**Sources**: Fireworks.ai, Together.ai, Modal, RunPod websites
**Why medium risk**:
- Public pricing/model lists (intended for customers)
- But ToS may prohibit automated scraping
- Competitive intelligence concern

**Mitigation**:
- Use public APIs where available
- Rate limit heavily (1 req/min)
- Only scrape publicly displayed data (no login walls)
- Respect robots.txt
- Attribute source clearly

---

#### **IDEs** (Plugin marketplaces)
**Sources**: VS Code marketplace, JetBrains plugins
**Why medium risk**:
- Marketplaces may have ToS restrictions
- Download counts may be considered proprietary metrics

**Mitigation**:
- Use official APIs (VS Code API, JetBrains API)
- Link to extensions, don't redistribute
- Factual data only (name, version, author)

---

#### **Jailbreaks** (Research datasets)
**Sources**: Academic red-teaming papers, HarmBench
**Why medium risk**:
- Academic use is fine
- Commercial use may be sensitive
- Some jailbreaks are actively harmful

**Mitigation**:
- Research/defensive context only
- Cite academic papers
- No "how-to" guides, just catalog existence
- Consider ethical review

---

### 🚨 Legal=2 (Higher Risk)

#### **Routers** (Pricing/routing logic)
**Sources**: OpenRouter, LiteLLM, Portkey, Unify
**Why higher risk**:
- Real-time pricing is core IP
- ToS often prohibit automated scraping
- Competitive intelligence directly impacts their business

**Why we rated it 2**:
- **OpenRouter**: Public API exists, but scraping pricing may violate ToS
- **LiteLLM**: Open-source (MIT), GitHub data is safe
- **Portkey/Unify**: Proprietary, likely ToS restrictions

**Mitigation** (if pursued later):
- Use public APIs only (request API keys)
- Manual spot-checks instead of automated scraping
- Partner discussions ("Can we include your data?")
- Focus on open-source routers (LiteLLM)

**Recommendation**: Skip pricing for bootstrap, revisit with partnerships

---

#### **Apps** (Consumer chat UIs)
**Sources**: ChatGPT, Claude, Gemini feature lists
**Why higher risk**:
- Feature comparisons may scrape proprietary UIs
- App store data may have ToS restrictions
- Login-walled features (can't ethically scrape)

**Mitigation**:
- Public marketing pages only (no app scraping)
- Manual curation from public announcements
- Avoid comparative claims without verification

---

### 🚨 Legal=1 (Highest Risk - Avoid)

**None in current list** - but examples to avoid:
- Scraping behind login walls
- Bypassing paywalls
- Ignoring robots.txt
- Reverse-engineering proprietary APIs
- User-generated content without permission

---

## General Safe Scraping Practices

### ✅ Always Do
1. **Respect robots.txt**: Check before scraping any domain
2. **Rate limit**: Max 1 request/sec per domain (slower for sensitive sources)
3. **User-Agent**: Identify yourself (`SloopAlmanac/1.0 (+https://sloop.so/almanac)`)
4. **Attribution**: Every data point has `source_url` and `scraped_at`
5. **Cache**: Don't re-scrape identical data (check ETags, Last-Modified)
6. **Public only**: No login walls, no API key abuse
7. **Factual focus**: Facts/stats (safe) vs. creative content (risky)

### ❌ Never Do
1. Ignore robots.txt
2. DDoS (too many requests)
3. Scrape behind authentication
4. Bypass paywalls
5. Claim scraped content as original
6. Strip copyright notices
7. Violate explicit ToS

---

## Recommended Scraping Stack

```python
# Example: Safe scraping with compliance
import requests
import time
from urllib.robotparser import RobotFileParser

class SafeScraper:
    def __init__(self, base_url):
        self.base_url = base_url
        self.rate_limit = 1.0  # seconds between requests
        self.last_request = 0

        # Check robots.txt
        self.robots = RobotFileParser()
        self.robots.set_url(f"{base_url}/robots.txt")
        self.robots.read()

    def can_fetch(self, url):
        return self.robots.can_fetch("SloopAlmanac/1.0", url)

    def fetch(self, url):
        if not self.can_fetch(url):
            raise PermissionError(f"robots.txt disallows: {url}")

        # Rate limiting
        elapsed = time.time() - self.last_request
        if elapsed < self.rate_limit:
            time.sleep(self.rate_limit - elapsed)

        headers = {
            "User-Agent": "SloopAlmanac/1.0 (+https://sloop.so/almanac)",
            "Accept": "application/json"
        }

        response = requests.get(url, headers=headers, timeout=10)
        self.last_request = time.time()

        return response
```

---

## When to Ask Permission

**Consider reaching out first**:
- Small companies/projects (be respectful)
- Academic research groups (they often say yes)
- Ambiguous ToS (better safe than sorry)
- Partnership potential (turn scraping into collaboration)

**Email template**:
```
Subject: Request to include [Product] in Sloop Almanac

Hi [Team],

We're building Sloop Almanac, an open-source directory of AI models,
benchmarks, and tooling (CC0 license, non-commercial).

We'd like to include [Product]'s publicly displayed data:
- Model availability
- Benchmark scores
- [specific data points]

Source attribution: [URL]
Update frequency: [weekly/monthly]

Is this acceptable? Happy to adjust or remove if preferred.

Thanks,
Sloop Team
https://sloop.so/almanac
```

---

## Legal Review Checklist (Before Launch)

- [ ] All scraped sources documented in `SOURCES.md`
- [ ] Attribution in every data file (`source_url`, `scraped_at`)
- [ ] Robots.txt compliance logged
- [ ] Rate limiting enforced (<1 req/sec)
- [ ] No login-walled content
- [ ] No proprietary API abuse
- [ ] Factual data only (no creative copying)
- [ ] License compatibility checked (our CC0 doesn't conflict with sources)
- [ ] ToS review for top 20 sources

---

## If You Get a Takedown Request

1. **Respond immediately** (within 24 hours)
2. **Remove data** (don't argue first)
3. **Document**: What was removed, when, why
4. **Review**: Was it actually a problem, or misunderstanding?
5. **Discuss**: Offer to attribute differently, partner instead
6. **Update policy**: Add to "do not scrape" list

**Remember**: Goodwill > one data source. Comply fast, discuss later.

---

## Summary: Bootstrap Priority (Legal=5 sources)

**Phase 1 - Safest sources**:
1. Hugging Face API (models, benchmarks)
2. Papers with Code (benchmarks)
3. GitHub repos (formats, tokenizers)
4. arXiv (papers metadata)
5. Common Crawl (dataset catalog)

**Phase 2 - Low risk (Legal=4)**:
- Provider websites (factual info only)
- LMSYS leaderboard (with care)
- OSS tool repos

**Phase 3 - Medium risk (Legal=3)**:
- Host pricing (public pages, slow rate)

**Defer**:
- Router pricing (Legal=2) - need partnerships
- Consumer apps (Legal=2) - manual curation only

---

**Golden rule**: If in doubt, link instead of scrape. Attribution + hyperlinks = safe, SEO-friendly, legally clean.
