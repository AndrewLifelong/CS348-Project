from db import get_connection

# Helper function to retrieve the current role
def get_role():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT role FROM applications WHERE application_id = %s",
                (1,)
            )
            return cur.fetchone()["role"]


original_role = get_role()
print("Original role:", original_role)

# Test automatic commit
with get_connection() as conn:
    with conn.cursor() as cur:
        cur.execute(
            "UPDATE applications SET role = %s WHERE application_id = %s",
            ("Commit Test", 1)
        )

print("After automatic commit:", get_role())

# Test automatic rollback
try:
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "UPDATE applications SET role = %s WHERE application_id = %s",
                ("Rollback Test", 1)
            )

            # Intentionally cause an exception
            raise Exception("Intentional transaction failure")

except Exception as e:
    print("Exception caught:", e)

print("After automatic rollback:", get_role())

# Restore original data
with get_connection() as conn:
    with conn.cursor() as cur:
        cur.execute(
            "UPDATE applications SET role = %s WHERE application_id = %s",
            (original_role, 1)
        )

print("Restored original role:", get_role())




