from neo4j import GraphDatabase
from django.conf import settings

class Neo4jConnection:
    def __init__(self):
        config = settings.NEO4J_CONFIG
        self.driver = GraphDatabase.driver(
            config['URI'],
            auth=(config['USERNAME'], config['PASSWORD'])
        )
    
    def close(self):
        self.driver.close()
    
    def query(self, query, parameters=None):
        with self.driver.session() as session:
            result = session.run(query, parameters or {})
            return [record for record in result]

neo4j_db = Neo4jConnection()