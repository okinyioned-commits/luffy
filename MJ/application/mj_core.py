"""MJ Core: local, rights-aware scholarly resource registry (Python standard library only)."""
from __future__ import annotations
import hashlib, json, sqlite3, uuid
from datetime import datetime, timezone
from pathlib import Path

SCHEMA = """
PRAGMA foreign_keys=ON;
CREATE TABLE IF NOT EXISTS sources (
 id TEXT PRIMARY KEY, name TEXT NOT NULL, source_type TEXT NOT NULL,
 url TEXT NOT NULL, access_model TEXT NOT NULL DEFAULT 'unknown',
 terms_url TEXT, status TEXT NOT NULL DEFAULT 'proposed',
 created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS resources (
 id TEXT PRIMARY KEY, title TEXT NOT NULL, creators TEXT NOT NULL DEFAULT '[]',
 resource_type TEXT NOT NULL, publication_year INTEGER, doi TEXT, isbn TEXT,
 source_id TEXT REFERENCES sources(id), source_url TEXT,
 abstract TEXT, subjects TEXT NOT NULL DEFAULT '[]', language TEXT,
 access_status TEXT NOT NULL DEFAULT 'unknown',
 rights_basis TEXT NOT NULL DEFAULT 'unreviewed',
 licence TEXT, retention_allowed INTEGER NOT NULL DEFAULT 0,
 distribution_allowed INTEGER NOT NULL DEFAULT 0,
 verification_level TEXT NOT NULL DEFAULT 'V0',
 file_sha256 TEXT, created_at TEXT NOT NULL, updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS events (
 id TEXT PRIMARY KEY, entity_type TEXT NOT NULL, entity_id TEXT NOT NULL,
 action TEXT NOT NULL, details TEXT NOT NULL, created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_resources_title ON resources(title);
CREATE INDEX IF NOT EXISTS idx_resources_doi ON resources(doi);
CREATE INDEX IF NOT EXISTS idx_resources_source ON resources(source_id);
"""

def now():
    return datetime.now(timezone.utc).isoformat()

class MJRegistry:
    def __init__(self, db_path="data/mj.sqlite3"):
        self.db_path = str(db_path)
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        with self.connect() as db: db.executescript(SCHEMA)

    def connect(self):
        db = sqlite3.connect(self.db_path)
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys=ON")
        return db

    def audit(self, db, entity_type, entity_id, action, details):
        db.execute("INSERT INTO events VALUES(?,?,?,?,?,?)",
          (str(uuid.uuid4()), entity_type, entity_id, action,
           json.dumps(details, ensure_ascii=False), now()))

    def add_source(self, name, source_type, url, access_model="unknown", terms_url=None):
        if not all([name.strip(), source_type.strip(), url.startswith(("https://","http://"))]):
            raise ValueError("Source requires a name, type and valid HTTP(S) URL")
        sid, ts = str(uuid.uuid4()), now()
        with self.connect() as db:
            db.execute("INSERT INTO sources VALUES(?,?,?,?,?,?,?,?)",
              (sid,name.strip(),source_type.strip(),url,access_model,terms_url,"proposed",ts))
            self.audit(db,"source",sid,"source_registered",{"name":name,"url":url})
        return self.get_source(sid)

    def get_source(self, sid):
        with self.connect() as db:
            row=db.execute("SELECT * FROM sources WHERE id=?",(sid,)).fetchone()
            return dict(row) if row else None

    def add_resource(self, title, resource_type, source_id=None, **fields):
        if not title.strip() or not resource_type.strip(): raise ValueError("Title and resource_type are required")
        if source_id and not self.get_source(source_id): raise ValueError("Unknown source_id")
        rid, ts = str(uuid.uuid4()), now()
        creators=json.dumps(fields.get("creators",[]),ensure_ascii=False)
        subjects=json.dumps(fields.get("subjects",[]),ensure_ascii=False)
        with self.connect() as db:
            db.execute("""INSERT INTO resources
            (id,title,creators,resource_type,publication_year,doi,isbn,source_id,source_url,
             abstract,subjects,language,access_status,rights_basis,licence,retention_allowed,
             distribution_allowed,verification_level,file_sha256,created_at,updated_at)
            VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (rid,title.strip(),creators,resource_type,fields.get("publication_year"),
             fields.get("doi"),fields.get("isbn"),source_id,fields.get("source_url"),
             fields.get("abstract"),subjects,fields.get("language"),
             fields.get("access_status","unknown"),fields.get("rights_basis","unreviewed"),
             fields.get("licence"),int(bool(fields.get("retention_allowed",False))),
             int(bool(fields.get("distribution_allowed",False))),"V0",None,ts,ts))
            self.audit(db,"resource",rid,"resource_registered",{"title":title,"source_id":source_id})
        return self.get_resource(rid)

    def get_resource(self, rid):
        with self.connect() as db:
            row=db.execute("SELECT * FROM resources WHERE id=?",(rid,)).fetchone()
            if not row: return None
            out=dict(row); out["creators"]=json.loads(out["creators"]); out["subjects"]=json.loads(out["subjects"])
            return out

    def search(self, query="", limit=50):
        limit=max(1,min(int(limit),200))
        with self.connect() as db:
            rows=db.execute("""SELECT id,title,resource_type,publication_year,doi,source_url,
            access_status,rights_basis,verification_level FROM resources
            WHERE (?='' OR title LIKE ? OR abstract LIKE ? OR doi LIKE ?)
            ORDER BY updated_at DESC LIMIT ?""",
            (query,f"%{query}%",f"%{query}%",f"%{query}%",limit)).fetchall()
            return [dict(r) for r in rows]

    def set_rights(self, rid, rights_basis, licence=None, retention_allowed=False, distribution_allowed=False):
        allowed={"open_license","public_domain","institutional_license","individual_authorisation",
                 "metadata_only","permission_pending","restricted","unreviewed"}
        if rights_basis not in allowed: raise ValueError("Unsupported rights_basis")
        if rights_basis in {"metadata_only","permission_pending","restricted","unreviewed"}:
            retention_allowed=False; distribution_allowed=False
        with self.connect() as db:
            cur=db.execute("""UPDATE resources SET rights_basis=?,licence=?,retention_allowed=?,
            distribution_allowed=?,updated_at=? WHERE id=?""",
            (rights_basis,licence,int(retention_allowed),int(distribution_allowed),now(),rid))
            if not cur.rowcount: raise KeyError("Resource not found")
            self.audit(db,"resource",rid,"rights_assessed",{"basis":rights_basis,
              "retention_allowed":bool(retention_allowed),"distribution_allowed":bool(distribution_allowed)})
        return self.get_resource(rid)

    def record_retrieval(self, rid, route, outcome, retained_file_bytes=None):
        """Fail closed until server-side identity, entitlement and rights checks exist."""
        if not self.get_resource(rid):
            raise KeyError("Resource not found")
        raise PermissionError(
            "Retrieval is disabled: authenticated identity, source entitlement, "
            "purpose, permitted action and approval evidence are not yet enforced"
        )

    def verify(self, rid, level, evidence):
        levels=["V0","V1","V2","V3","V4"]
        if level not in levels: raise ValueError("Verification level must be V0–V4")
        if not evidence or not evidence.strip(): raise ValueError("Verification evidence is required")
        resource=self.get_resource(rid)
        if not resource: raise KeyError("Resource not found")
        if level=="V3" and not resource["file_sha256"]:
            raise ValueError("V3 requires a retained file with a recorded checksum")
        with self.connect() as db:
            db.execute("UPDATE resources SET verification_level=?,updated_at=? WHERE id=?",(level,now(),rid))
            self.audit(db,"resource",rid,"verification_recorded",{"level":level,"evidence":evidence})
        return self.get_resource(rid)

    def audit_log(self, entity_id=None, limit=100):
        with self.connect() as db:
            rows=db.execute("SELECT * FROM events WHERE (? IS NULL OR entity_id=?) ORDER BY created_at DESC LIMIT ?",
              (entity_id,entity_id,max(1,min(int(limit),500)))).fetchall()
            return [dict(r) for r in rows]

    def health(self):
        with self.connect() as db:
            return {"system":"MJ","status":"ok",
              "sources":db.execute("SELECT COUNT(*) FROM sources").fetchone()[0],
              "resources":db.execute("SELECT COUNT(*) FROM resources").fetchone()[0],
              "audit_events":db.execute("SELECT COUNT(*) FROM events").fetchone()[0]}
