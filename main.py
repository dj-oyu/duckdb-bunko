import streamlit as st
import duckdb

st.set_page_config(layout="wide")
st.title("My Streamlit App")

aozora = duckdb.connect("aozora_corpus_new.db", read_only=True)


def search_author(name: str = "") -> list[dict]:
    query = f"""
    FROM
        aozora.texts AS t
        JOIN aozora.works AS w USING (作品ID)
        JOIN aozora.authors AS a USING (人物ID)
    SELECT
        any_value(w.作品名) AS title,
        any_value(w.公開日::DATE) AS pubdate,
        any_value(t.本文字数) AS len,
        list(a.著者) AS author,
    {"WHERE author = '%' || $name || '%'" if name else ""}
    GROUP BY
        w.作品ID
    ORDER BY
        any_value(w.公開日::DATE) DESC
    LIMIT
        10
    """

    params = {"name": name} if name else {}
    
    return [
        {"title": v[0], "pubdate": v[1], "len": v[2], "author": v[3]}
        for v in aozora.execute(query, params).fetchall()
    ]

st.write(search_author())
