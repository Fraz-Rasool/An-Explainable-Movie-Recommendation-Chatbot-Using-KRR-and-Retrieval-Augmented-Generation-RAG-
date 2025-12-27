from rdflib import Graph, Namespace, RDF, Literal
import json
import re

def safe_uri(text):
    text = text.strip()
    text = re.sub(r"[^/w/-]", "_", text)
    text = re.sub(r"_+", "_", text)
    return text

EX = Namespace("http://example.org/krr/")

g = Graph()
g.bind("ex", EX)

# ---------- Load Entities ----------
with open("F:/Studiees/5th Semester/KRR/Project/structured_data/krr_entities.json", "r", encoding="utf-8") as f:
    entities = json.load(f)

movie_uri_map = {}

for ent in entities:
    movie_uri = EX[f"movie_{ent['id']}"]
    movie_uri_map[ent["title"]] = movie_uri

    g.add((movie_uri, RDF.type, EX.Movie))
    g.add((movie_uri, EX.title, Literal(ent["title"])))
    g.add((movie_uri, EX.rating, Literal(ent["rating"])))
    g.add((movie_uri, EX.release_date, Literal(ent["release_date"])))

    # Genres
    for genre in ent["genres"]:
        safe_genre = safe_uri(genre)
        genre_uri = EX[f"genre_{safe_genre}"]

        g.add((genre_uri, RDF.type, EX.Genre))
        g.add((genre_uri, EX.name, Literal(genre)))
        g.add((movie_uri, EX.hasGenre, genre_uri))

# ---------- Load Relations ----------
with open("F:/Studiees/5th Semester/KRR/Project/structured_data/krr_relations.json", "r", encoding="utf-8") as f:
    relations = json.load(f)

for rel in relations:
    src = movie_uri_map.get(rel["source"])
    safe_target = safe_uri(rel["target"])
    tgt = EX[f"genre_{safe_target}"]

    if src:
        g.add((src, EX[rel["relation"]], tgt))

# ---------- Save Knowledge Graph ----------
g.serialize("movie_kg.ttl", format="turtle")

print("✅ Knowledge Graph created successfully (URIs sanitized)")
