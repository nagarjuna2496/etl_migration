from app import create_app
def test_health():
 c=create_app().test_client(); r=c.get("/health"); assert r.status_code==200
