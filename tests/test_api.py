from app import create_app
def test_docs():
 c=create_app().test_client(); r=c.get("/api/docs"); assert r.status_code==200
