#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
knowledge_updater.py — Self-improving crawl pipeline for Skill #137
(Clinical Trial Design Analyzer, cluster: health-wellness).

This tool crawls authoritative domain sources and appends new knowledge
to SECOND-KNOWLEDGE-BRAIN.md, enabling the skill to stay current with
 evolving clinical trial design standards and evidence.

Usage:
    python tools/knowledge_updater.py [--dry-run] [--verbose]

Schedule: Weekly cron recommended.
Exit code: 0 on success (including graceful degradation), 1 on error.

Production features:
    - Comprehensive error handling with graceful degradation
    - Retry logic with exponential backoff
    - Deduplication by URL/DOI hash
    - Relevance scoring and filtering
    - Structured logging
    - Dry-run mode for testing
"""

from __future__ import annotations

import argparse
import hashlib
import json
import logging
import os
import re
import sys
from datetime import date, datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

# Configure structured logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('knowledge_updater.log', encoding='utf-8')
    ]
)
logger = logging.getLogger(__name__)

# Configuration
ARXIV_CATEGORIES = ["stat.ME", "stat.AP", "cs.LG"]
WEB_SOURCES = [
    "https://www.ich.org",
    "https://www.who.int/clinical-trials-registry-platform",
    "https://www.equator-network.org",
    "https://pubmed.ncbi.nlm.nih.gov"
]
SEARCH_QUERIES = [
    "clinical trial design adaptive estimand",
    "CONSORT SPIRIT reporting update",
    "sample size power calculation method",
    "trial ethics informed consent vulnerable",
    "ICH E9-R1 estimand implementation",
    "clinical trial bias control randomization"
]

RELEVANCE_KEYWORDS = [w for query in SEARCH_QUERIES for w in query.split()]
MIN_RELEVANCE_SCORE = 0.15  # Minimum relevance to include entry
MAX_RETRIES = 3
RETRY_BACKOFF_SECONDS = 2

# File paths
SCRIPT_DIR = Path(__file__).parent.resolve()
PROJECT_ROOT = SCRIPT_DIR.parent
BRAIN_FILE = PROJECT_ROOT / "SECOND-KNOWLEDGE-BRAIN.md"
CACHE_DIR = PROJECT_ROOT / ".cache"
CACHE_FILE = CACHE_DIR / "knowledge_cache.json"


class HashUtil:
    """Utility for generating and comparing content hashes."""

    @staticmethod
    def hash_url(url: str) -> str:
        """Generate SHA256 hash of URL for deduplication."""
        if not url:
            return ""
        return hashlib.sha256(url.encode("utf-8")).hexdigest()[:16]

    @staticmethod
    def hash_doi(doi: str) -> str:
        """Generate SHA256 hash of DOI for deduplication."""
        if not doi:
            return ""
        normalized = doi.lower().strip()
        if normalized.startswith("doi:"):
            normalized = normalized[4:]
        return hashlib.sha256(normalized.encode("utf-8")).hexdigest()[:16]


class BrainParser:
    """Parse and query SECOND-KNOWLEDGE-BRAIN.md."""

    def __init__(self, brain_path: Path):
        self.brain_path = brain_path
        self.content = ""
        self.existing_hashes = set()

    def load(self) -> bool:
        """Load brain file and extract existing hashes."""
        if not self.brain_path.exists():
            logger.error(f"Knowledge brain not found: {self.brain_path}")
            return False

        try:
            with open(self.brain_path, "r", encoding="utf-8") as f:
                self.content = f.read()
            self.existing_hashes = set(re.findall(r"<!--hash:([0-9a-f]{16})-->", self.content))
            logger.info(f"Loaded brain with {len(self.existing_hashes)} existing entries")
            return True
        except Exception as e:
            logger.error(f"Failed to load brain file: {e}")
            return False

    def is_duplicate(self, url: str = "", doi: str = "") -> bool:
        """Check if entry already exists in brain."""
        url_hash = HashUtil.hash_url(url) if url else ""
        doi_hash = HashUtil.hash_doi(doi) if doi else ""
        return url_hash in self.existing_hashes or doi_hash in self.existing_hashes

    def append_entries(self, entries: List[Dict[str, Any]]) -> int:
        """Append new entries to brain file."""
        if not entries:
            logger.info("No new entries to append")
            return 0

        try:
            today = date.today().isoformat()
            lines = []
            added_count = 0

            for entry in entries:
                url_hash = HashUtil.hash_url(entry.get("url", ""))
                lines.append(
                    f"- {today} — **{entry['title']}** ({entry['venue']}, {entry['year']}) "
                    f"[{entry['url']}] relevance={entry['relevance']:.2f} <!--hash:{url_hash}-->"
                )
                added_count += 1

            if added_count:
                with open(self.brain_path, "a", encoding="utf-8") as f:
                    f.write(f"\n### Auto-crawl {today}\n" + "\n".join(lines) + "\n")

            logger.info(f"Appended {added_count} new entries to {self.brain_path.name}")
            return added_count

        except Exception as e:
            logger.error(f"Failed to append entries: {e}")
            return 0


class RelevanceScorer:
    """Score relevance of research content to clinical trial design."""

    @staticmethod
    def score(title: str, abstract: str, keywords: List[str] = None) -> float:
        """
        Calculate relevance score based on keyword matches.

        Returns: float between 0.0 and 1.0
        """
        keywords = keywords or RELEVANCE_KEYWORDS
        text = (title + " " + abstract).lower()
        words = set(text.split())

        hits = sum(1 for k in keywords if k.lower() in text)
        if hits == 0:
            return 0.0

        # Normalize by keyword count, boost for exact phrase matches
        base_score = hits / len(keywords)
        phrase_bonus = sum(0.1 for k in keywords if k.lower() in title.lower())

        return min(base_score + phrase_bonus, 1.0)


class Crawl4AIFetcher:
    """Fetch content using crawl4ai with retry logic."""

    @staticmethod
    def is_available() -> bool:
        """Check if crawl4ai is available."""
        try:
            from crawl4ai import WebCrawler
            return True
        except ImportError:
            logger.warning("crawl4ai not available - will use graceful degradation")
            return False

    @staticmethod
    def fetch_url(url: str, max_retries: int = MAX_RETRIES) -> Optional[Dict[str, Any]]:
        """
        Fetch single URL with retry logic.

        Returns: Dict with 'markdown' and 'url', or None on failure.
        """
        if not Crawl4AIFetcher.is_available():
            return None

        from crawl4ai import WebCrawler

        for attempt in range(max_retries):
            try:
                crawler = WebCrawler()
                crawler.warmup()

                result = crawler.run(url=url)
                if result and hasattr(result, "markdown"):
                    logger.debug(f"Fetched {url} (attempt {attempt + 1})")
                    return {"markdown": result.markdown or "", "url": url}
                else:
                    logger.warning(f"Empty result from {url}")

            except Exception as e:
                wait_time = RETRY_BACKOFF_SECONDS ** (attempt + 1)
                logger.warning(f"Attempt {attempt + 1} failed for {url}: {e}. Retrying in {wait_time}s...")
                import time
                time.sleep(wait_time)

        logger.error(f"Failed to fetch {url} after {max_retries} attempts")
        return None


class ArXivParser:
    """Parse ArXiv RSS feeds for new papers."""

    ARXIV_BASE_URL = "https://arxiv.org"

    @staticmethod
    def fetch_recent(category: str) -> List[Dict[str, Any]]:
        """
        Fetch recent papers from ArXiv category.

        Returns: List of paper dicts with metadata.
        """
        entries = []
        url = f"{ArXivParser.ARXIV_BASE_URL}/list/{category.split()[0]}/recent"

        result = Crawl4AIFetcher.fetch_url(url)
        if not result:
            logger.warning(f"Could not fetch ArXiv category {category}")
            return entries

        markdown = result.get("markdown", "")
        entries.extend(ArXivParser._parse_arxiv_rss(markdown, category))

        return entries

    @staticmethod
    def _parse_arxiv_rss(markdown: str, category: str) -> List[Dict[str, Any]]:
        """Parse ArXiv markdown to extract paper metadata."""
        papers = []
        today_year = str(date.today().year)

        # Match ArXiv ID patterns: arXiv:YYYY.NNNNN or arXiv:YYMM.NNNNN
        pattern = r"(?:arXiv:)?(\d{4}\.\d{4,5}|\d{2}\d{2}\.\d{4,5})"
        matches = re.finditer(pattern, markdown)

        for match in matches:
            arxiv_id = match.group(1)
            papers.append({
                "title": f"ArXiv: {arxiv_id} ({category})",
                "authors": "-",
                "year": today_year,
                "venue": f"arXiv [{category}]",
                "url": f"https://arxiv.org/abs/{arxiv_id}",
                "abstract": "",
                "source": "arxiv",
                "category": category
            })

        logger.info(f"Parsed {len(papers)} papers from ArXiv category {category}")
        return papers


class WebSourceParser:
    """Parse authoritative web sources for updates."""

    @staticmethod
    def fetch_source_updates(source_url: str) -> List[Dict[str, Any]]:
        """
        Fetch updates from web source.

        Returns: List of update entries.
        """
        entries = []
        result = Crawl4AIFetcher.fetch_url(source_url)

        if result and result.get("markdown"):
            markdown = result["markdown"][:600]  # Truncate for storage
            entries.append({
                "title": f"Update scan: {source_url}",
                "authors": "-",
                "year": str(date.today().year),
                "venue": source_url,
                "url": source_url,
                "abstract": markdown,
                "source": "web_scan",
                "relevance_context": "domain authority update"
            })
            logger.debug(f"Captured update from {source_url}")

        return entries


class EntryProcessor:
    """Process, score, and filter entries."""

    def __init__(self, brain_parser: BrainParser):
        self.brain_parser = brain_parser
        self.scorer = RelevanceScorer()

    def process(self, raw_entries: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Process raw entries: score, filter duplicates, sort by relevance.

        Returns: List of processed entries ready for appending.
        """
        processed = []

        for entry in raw_entries:
            # Skip duplicates
            if self.brain_parser.is_duplicate(
                url=entry.get("url"),
                doi=entry.get("doi", "")
            ):
                logger.debug(f"Skipping duplicate: {entry.get('title', 'Unknown')}")
                continue

            # Score relevance
            relevance = self.scorer.score(
                title=entry.get("title", ""),
                abstract=entry.get("abstract", "")
            )

            if relevance < MIN_RELEVANCE_SCORE:
                logger.debug(f"Skipping low relevance ({relevance:.2f}): {entry.get('title', 'Unknown')}")
                continue

            # Add relevance to entry
            entry["relevance"] = relevance
            processed.append(entry)

        # Sort by relevance descending
        processed.sort(key=lambda e: e.get("relevance", 0), reverse=True)

        logger.info(f"Processed {len(processed)} high-relevance entries from {len(raw_entries)} raw entries")
        return processed


class CacheManager:
    """Manage crawl cache for incremental updates."""

    @staticmethod
    def load() -> Dict[str, Any]:
        """Load cache from disk."""
        CACHE_DIR.mkdir(exist_ok=True)

        if CACHE_FILE.exists():
            try:
                with open(CACHE_FILE, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception as e:
                logger.warning(f"Failed to load cache: {e}")

        return {"last_crawl": None, "seen_urls": []}

    @staticmethod
    def save(cache: Dict[str, Any]):
        """Save cache to disk."""
        CACHE_DIR.mkdir(exist_ok=True)

        try:
            with open(CACHE_FILE, "w", encoding="utf-8") as f:
                json.dump(cache, f, indent=2)
        except Exception as e:
            logger.warning(f"Failed to save cache: {e}")


def fetch_all_entries() -> List[Dict[str, Any]]:
    """
    Fetch entries from all sources.

    Returns: Combined list of all raw entries.
    """
    all_entries = []

    # Fetch from ArXiv
    for category in ARXIV_CATEGORIES:
        try:
            papers = ArXivParser.fetch_recent(category)
            all_entries.extend(papers)
        except Exception as e:
            logger.warning(f"ArXiv fetch failed for {category}: {e}")

    # Fetch from web sources
    for source in WEB_SOURCES:
        try:
            updates = WebSourceParser.fetch_source_updates(source)
            all_entries.extend(updates)
        except Exception as e:
            logger.warning(f"Web source fetch failed for {source}: {e}")

    logger.info(f"Fetched {len(all_entries)} total raw entries")
    return all_entries


def main(dry_run: bool = False, verbose: bool = False) -> int:
    """
    Main execution function.

    Args:
        dry_run: If True, simulate without writing to brain
        verbose: Enable detailed logging

    Returns: 0 on success, 1 on error
    """
    if verbose:
        logging.getLogger().setLevel(logging.DEBUG)

    logger.info("=" * 60)
    logger.info("Knowledge Updater for Clinical Trial Design Analyzer (Skill #137)")
    logger.info("=" * 60)

    # Load brain
    brain = BrainParser(BRAIN_FILE)
    if not brain.load():
        return 1  # Error if brain can't be loaded

    # Fetch all entries
    raw_entries = fetch_all_entries()

    if not raw_entries:
        logger.info("No entries fetched (graceful degradation)")
        return 0

    # Process entries
    processor = EntryProcessor(brain)
    processed_entries = processor.process(raw_entries)

    if not processed_entries:
        logger.info("No high-relevance entries after processing")
        return 0

    # Summary of what would be added
    logger.info(f"Entries to add: {len(processed_entries)}")
    for entry in processed_entries[:5]:  # Show top 5
        logger.info(f"  - {entry['title']} (relevance={entry['relevance']:.2f})")

    if dry_run:
        logger.info("[DRY RUN] Would append entries but not writing")
        return 0

    # Append to brain
    added = brain.append_entries(processed_entries)

    # Update cache
    cache = CacheManager.load()
    cache["last_crawl"] = datetime.now().isoformat()
    CacheManager.save(cache)

    logger.info(f"[COMPLETE] Added {added} new entries to {BRAIN_FILE.name}")
    return 0


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Update Clinical Trial Design Analyzer knowledge base"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Simulate crawl without writing to brain file"
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Enable verbose logging"
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    sys.exit(main(dry_run=args.dry_run, verbose=args.verbose))
