CREATE (:User {id: 1, username: 'jan_kowalski', email: 'jan@example.com'});
CREATE (:User {id: 2, username: 'anna_nowak', email: 'anna@example.com'});
CREATE (:Post {id: 101, title: 'First Post'});
MATCH (u:User {id: 1}), (p:Post {id: 101}) CREATE (u)-[:PUBLISHED]->(p);
CREATE (:Post {id: 102, title: 'Second Post'});
MATCH (u:User {id: 1}), (p:Post {id: 102}) CREATE (u)-[:PUBLISHED]->(p);
CREATE (:Post {id: 103, title: 'Anna Blog'});
MATCH (u:User {id: 2}), (p:Post {id: 103}) CREATE (u)-[:PUBLISHED]->(p);
