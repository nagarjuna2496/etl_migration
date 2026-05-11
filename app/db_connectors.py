from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError, SQLAlchemyError
from .security import decrypt_secret


class ConnectorFactory:
    @staticmethod
    def build_url(c):
        p = decrypt_secret(c.password_encrypted)
        t = c.db_type.lower()
        m = {
            "mssql": f"mssql+pyodbc://{c.username}:{p}@{c.host}:{c.port}/{c.database_name}?driver=ODBC+Driver+17+for+SQL+Server",
            "mysql": f"mysql+pymysql://{c.username}:{p}@{c.host}:{c.port}/{c.database_name}",
            "postgresql": f"postgresql+psycopg2://{c.username}:{p}@{c.host}:{c.port}/{c.database_name}",
            "oracle": f"oracle+cx_oracle://{c.username}:{p}@{c.host}:{c.port}/?service_name={c.database_name}",
            "snowflake": f"snowflake://{c.username}:{p}@{c.host}/{c.database_name}",
        }
        return m.get(t)

    @staticmethod
    def test_connection(c):
        url = ConnectorFactory.build_url(c)
        if not url:
            return False, "Unsupported/driverless target"

        try:
            engine = create_engine(url, pool_pre_ping=True, pool_size=5, max_overflow=10)
            with engine.connect() as con:
                con.execute(text("SELECT 1"))
            return True, "Connection successful"
        except OperationalError as exc:
            msg = str(exc.orig) if getattr(exc, "orig", None) else str(exc)
            if "does not exist" in msg.lower():
                return (
                    False,
                    f"Database '{c.database_name}' does not exist on {c.host}:{c.port}. Create it first or update this connection.",
                )
            return False, f"Connection failed: {msg}"
        except SQLAlchemyError as exc:
            return False, f"Connection failed: {exc}"
