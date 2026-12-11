import argparse, os, sqlite3
DB = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "catalog.db")
def main():
    p = argparse.ArgumentParser(description="Search skill-ai catalog")
    p.add_argument("query", nargs="?", default="")
    p.add_argument("--section", "-s", default="")
    p.add_argument("--source", default="")
    p.add_argument("--limit", "-n", type=int, default=25)
    args = p.parse_args()
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    where, params = ["1=1"], []
    if args.query:
        q = args.query.strip()
        if "-" in q and '"' not in q:
            q = " ".join(f'"{t}"' if "-" in t and t.upper() not in ("AND","OR","NOT") else t for t in q.split())
        where.append("id IN (SELECT rowid FROM skills_fts WHERE skills_fts MATCH ?)")
        params.append(q)
    if args.section:
        where.append("section = ?")
        params.append(args.section)
    if args.source:
        where.append("source = ?")
        params.append(args.source)
    sql = f"SELECT * FROM skills WHERE {' AND '.join(where)} ORDER BY CASE source WHEN 'custom' THEN 1 WHEN 'local' THEN 2 WHEN 'github' THEN 3 ELSE 4 END, install_count DESC LIMIT ?"
    params.append(args.limit)
    rows = conn.execute(sql, params).fetchall()
    print(f"Found {len(rows)} skill(s):")
    for i, r in enumerate(rows, 1):
        print(f"{i:2d}. [{r['source']}] {r['norm_name']} | {r['section']} | {r['security_status']}")
        print(f"    path/url: {r['rel_path']} | {r['description'][:150]}")
if __name__ == "__main__":
    main()
