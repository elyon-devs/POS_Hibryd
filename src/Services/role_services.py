class RoleService:
    def __init__(self, db):
        """
        db: función que retorna una conexión MySQL
        Ej: RoleService(get_connection)
        """
        self.db = db

    # -------------------------
    # CREATE
    # -------------------------
    def create_role(self, name: str) -> dict:
        conn = None
        cursor = None

        try:
            conn = self.db()
            cursor = conn.cursor()

            cursor.execute(
                "INSERT INTO roles (name) VALUES (%s)",
                (name,)
            )

            conn.commit()

            return {
                "message": "Role created successfully",
                "id": cursor.lastrowid
            }

        except Exception as e:
            return {"error": str(e)}

        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()

    # -------------------------
    # READ ONE
    # -------------------------
    def get_role_by_id(self, role_id: int) -> dict | None:
        conn = None
        cursor = None

        try:
            conn = self.db()
            cursor = conn.cursor(dictionary=True)

            cursor.execute(
                "SELECT id, name FROM roles WHERE id = %s",
                (role_id,)
            )

            role = cursor.fetchone()
            return role

        except Exception as e:
            return {"error": str(e)}

        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()

    # -------------------------
    # READ ALL
    # -------------------------
    def get_all_roles(self) -> list:
        conn = None
        cursor = None

        try:
            conn = self.db()
            cursor = conn.cursor(dictionary=True)

            cursor.execute("SELECT id, name FROM roles")
            roles = cursor.fetchall()

            return roles

        except Exception as e:
            return [{"error": str(e)}]

        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()

    # -------------------------
    # UPDATE
    # -------------------------
    def update_role(self, role_id: int, name: str) -> dict:
        conn = None
        cursor = None

        try:
            conn = self.db()
            cursor = conn.cursor()

            cursor.execute(
                "UPDATE roles SET name = %s WHERE id = %s",
                (name, role_id)
            )

            conn.commit()

            return {"message": "Role updated successfully"}

        except Exception as e:
            return {"error": str(e)}

        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()

    # -------------------------
    # DELETE
    # -------------------------
    def delete_role(self, role_id: int) -> dict:
        conn = None
        cursor = None

        try:
            conn = self.db()
            cursor = conn.cursor()

            cursor.execute(
                "DELETE FROM roles WHERE id = %s",
                (role_id,)
            )

            conn.commit()

            return {"message": "Role deleted successfully"}

        except Exception as e:
            return {"error": str(e)}

        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()
