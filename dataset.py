import sqlite3

def generate_annotated_schema(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Get all table names
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = [row[0] for row in cursor.fetchall()]

    schema_lines = []

    for table in tables:
        # Get column info
        cursor.execute(f"PRAGMA table_info({table})")
        columns = cursor.fetchall()
        pk_cols = {col[1] for col in columns if col[5] == 1}

        # Get foreign key info
        cursor.execute(f"PRAGMA foreign_key_list({table})")
        fks = cursor.fetchall()
        fk_map = {fk[3]: f"{fk[2]}.{fk[4]}" for fk in fks}

        # Build column definitions
        col_defs = []
        for col in columns:
            name = col[1]
            if name in pk_cols:
                col_defs.append(f"{name} PRIMARY KEY")
            elif name in fk_map:
                col_defs.append(f"{name} FOREIGN KEY → {fk_map[name]}")
            else:
                col_defs.append(name)
        
        schema_lines.append(f"{table}({', '.join(col_defs)})")

    conn.close()
    return "Schema:\n" + "\n".join(schema_lines)

# Example usage
schema = generate_annotated_schema("Chinook_Sqlite.sqlite")