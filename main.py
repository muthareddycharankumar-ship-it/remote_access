from fastapi import FastAPI
import psycopg2
import uuid
import os
import time

app = FastAPI()

def get_conn():
    return psycopg2.connect(
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASS"),
        host=os.getenv("DB_HOST")
    )

PORT_POOL = list(range(19000, 29000))

def get_free_port(conn):
    cur = conn.cursor()
    cur.execute("SELECT port FROM devices")
    used = {row[0] for row in cur.fetchall()}
    for port in PORT_POOL:
        if port not in used:
            return port
    return None

@app.post("/register")
def register():
    conn = get_conn()
    device_id = str(uuid.uuid4())
    port = get_free_port(conn)

    cur = conn.cursor()
    cur.execute(
        "INSERT INTO devices (device_id, port) VALUES (%s, %s)",
        (device_id, port)
    )
    conn.commit()
    conn.close()

    return {"device_id": device_id, "port": port}

@app.get("/devices")
def devices():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT device_id, port FROM devices")
    data = cur.fetchall()
    conn.close()
    return data