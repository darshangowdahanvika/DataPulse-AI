import os

import psycopg2
from dotenv import load_dotenv


load_dotenv()


def _streamlit_secrets():
    try:
        import streamlit as st

        return st.secrets
    except Exception:
        return {}


def connect_database():
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        secrets = _streamlit_secrets()
        try:
            database_url = secrets.get("DATABASE_URL")
        except Exception:
            database_url = None

    if database_url:
        return psycopg2.connect(database_url, connect_timeout=10)

    secrets = _streamlit_secrets()
    try:
        postgres_secrets = secrets.get("postgres", {})
    except Exception:
        postgres_secrets = {}

    def setting(name):
        return (
            os.getenv(name)
            or postgres_secrets.get(name.lower())
            or postgres_secrets.get(name)
        )

    host = setting("DB_HOST")
    database = setting("DB_NAME")
    user = setting("DB_USER")
    password = setting("DB_PASSWORD")
    port = setting("DB_PORT")

    if not all((host, database, user, password)):
        raise RuntimeError(
            "Database configuration not found. Set DATABASE_URL or DB_HOST, "
            "DB_NAME, DB_USER, and DB_PASSWORD."
        )

    return psycopg2.connect(
        host=host,
        database=database,
        user=user,
        password=password,
        port=port or "5432",
        connect_timeout=10,
    )
