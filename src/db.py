from sqlalchemy import create_engine, Column, Integer, String, Text, MetaData, Table
import json

def init_db(sqlite_path="outputs/esi.db"):
    engine = create_engine(f"sqlite:///{sqlite_path}")
    meta = MetaData()

    files = Table('files', meta,
        Column('id', Integer, primary_key=True),
        Column('file_path', String, unique=True),
        Column('sha256', String),
        Column('metadata', Text),
    )
    meta.create_all(engine)
    return engine, files

def load_manifest(engine, files_table, manifest_path, metadata_path):
    with engine.begin() as conn:
        manifest = json.load(open(manifest_path))
        metadata = json.load(open(metadata_path))
        meta_map = {m['file']: json.dumps(m['meta']) for m in metadata}
        for m in manifest:
            conn.execute(files_table.insert().values(
                file_path=m['stored_path'],
                sha256=m['sha256'],
                metadata=meta_map.get(m['stored_path'], "{}")
            ))
    print("Loaded DB")
