from rdflib import Graph, Namespace

KG_PATH = "F:\Studiees\5th Semester\KRR\Project\step_3_knowledge_graph\movie_kg.ttl"
EX = Namespace("http://example.org/krr/")

def load_graph():
    g = Graph()
    g.parse(KG_PATH, format="turtle")
    return g

def get_movies_by_genre(genre_name):
    g = load_graph()
    query = f"""
    SELECT ?movie WHERE {{
        ?movie <{EX.hasGenre}> <{EX['genre_' + genre_name]}> .
    }}
    """
    return [str(row[0]) for row in g.query(query)]
