#!/usr/bin/env python3
"""Count who cites a researcher, split into self, co-author and independent citations.

    python independent_citations.py 0000-0001-6187-6610
    python independent_citations.py A5023888391 --csv citing.csv

Data: OpenAlex (https://openalex.org, CC0). No packages to install. A free OpenAlex key
(https://openalex.org/settings/api) raises the daily allowance tenfold: put it in OPENALEX_API_KEY.
"""
import argparse
import csv
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.openalex.org"


def get(path, **params):
    if os.environ.get("OPENALEX_API_KEY"):
        params["api_key"] = os.environ["OPENALEX_API_KEY"]
    url = f"{API}/{path}?{urllib.parse.urlencode(params, safe=':|,')}"
    for attempt in range(5):
        try:
            with urllib.request.urlopen(url, timeout=60) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            if error.code not in (429, 500, 502, 503, 504) or attempt == 4:
                raise SystemExit(f"OpenAlex answered {error.code}: {error.read(300).decode(errors='replace')}")
            time.sleep(2 ** attempt)


def every(path, **params):
    """Every result of a list, 200 at a time (OpenAlex pages up to 10,000 results this way)."""
    page = 1
    while True:
        data = get(path, per_page=200, page=page, **params)
        yield from data["results"]
        if page * 200 >= min(data["meta"]["count"], 10_000):
            return
        page += 1


def short(openalex_id):
    return openalex_id.rsplit("/", 1)[-1]


def people(work):
    return {short(a["author"]["id"]): a["author"]["display_name"] for a in work["authorships"] if a["author"].get("id")}


def find_author(who):
    who = who.strip().rstrip("/").rsplit("/", 1)[-1]
    if re.fullmatch(r"\d{4}-\d{4}-\d{4}-\d{3}[\dXx]", who):
        return get(f"authors/orcid:{who.upper()}", select="id,display_name,works_count,cited_by_count")
    if re.fullmatch(r"[Aa]\d+", who):
        return get(f"authors/{who.upper()}", select="id,display_name,works_count,cited_by_count")
    raise SystemExit("Give an ORCID iD (0000-0000-0000-0000) or an OpenAlex author id (A123...).")


def count(who):
    author = find_author(who)
    me = short(author["id"])

    papers, coauthors = {}, {}
    for work in every("works", filter=f"author.id:{me}", select="id,title,publication_year,cited_by_count,authorships"):
        papers[short(work["id"])] = work
        coauthors.update(people(work))
    coauthors.pop(me, None)

    # Ask for the papers that cite any of a batch at once, and keep each citing paper one time. A batch holds at most
    # 50 papers with about 9,000 citations together, because OpenAlex pages through no more than 10,000 results.
    batches, size = [[]], 0
    for key, work in papers.items():
        cites = work["cited_by_count"]
        if not cites:
            continue
        if batches[-1] and (size + cites > 9_000 or len(batches[-1]) == 50):
            batches.append([])
            size = 0
        batches[-1].append(key)
        size += cites
        if cites > 10_000:
            print(f"Only 10,000 of the {cites:,} papers citing \"{work['title']}\" are read.")
    citing = {}
    for batch in filter(None, batches):
        for work in every("works", filter="cites:" + "|".join(batch),
                          select="id,doi,title,publication_year,authorships,referenced_works"):
            citing[short(work["id"])] = work

    rows = []
    for key, work in citing.items():
        authors = people(work)
        shared = sorted(coauthors[a] for a in authors if a in coauthors)
        kind = "self" if me in authors else "co-author" if shared else "independent" if authors else "no authors listed"
        rows.append({
            "kind": kind,
            "year": work["publication_year"],
            "citing_paper": work["title"],
            "doi": work["doi"] or f"https://openalex.org/{key}",
            "citing_authors": "; ".join(authors.values()),
            "co_authors_among_them": "; ".join(shared),
            "your_papers_it_cites": sum(short(r) in papers for r in work["referenced_works"]),
        })
    return author, papers, rows


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("who", help="ORCID iD or OpenAlex author id")
    parser.add_argument("--csv", help="write every citing paper to this file")
    args = parser.parse_args()

    author, papers, rows = count(args.who)
    print(f"{author['display_name']}: {len(papers)} papers, cited by {len(rows)} different papers\n")
    for kind in ("independent", "co-author", "self", "no authors listed"):
        some = [row for row in rows if row["kind"] == kind]
        citations = sum(row["your_papers_it_cites"] for row in some)
        if some:
            print(f"{kind:>18}: {len(some):>6} papers ({len(some) / len(rows):.0%}), {citations} citations")
    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.DictWriter(file, fieldnames=list(rows[0]) if rows else ["kind"])
            writer.writeheader()
            writer.writerows(sorted(rows, key=lambda r: (r["kind"] != "independent", -(r["year"] or 0))))
        print(f"\nEvery citing paper is in {args.csv}")


if __name__ == "__main__":
    main()
