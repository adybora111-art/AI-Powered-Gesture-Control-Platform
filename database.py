import sqlite3
import csv
from datetime import datetime


class GestureDatabase:
    def is_connected(self):
      try:
          self.conn.execute("SELECT 1")
           return True
      except sqlite3.Error:
            return False

    def __init__(self):

        self.conn = sqlite3.connect(
            "gesture_logs.db",
            check_same_thread=False
        )

        self.cursor = self.conn.cursor()

        self.create_table()
        

    def create_table(self):

        try:
           self.cursor.execute("""
           INSERT INTO gesture_logs(
           timestamp,
           gesture,
           value
    )
          VALUES(?,?,?)
          """, (
          timestamp,
          gesture,
          value
    ))

        self.conn.commit()

        except sqlite3.Error as e:
          print("Database error:", e)
          self.conn.rollback()

    def log_action(
        self,
        gesture,
        value
        
    ):
        if not isinstance(gesture, str) or not gesture.strip():
            return
        if not isinstance(value, int) or isinstance(value, bool) or value < 0:
            return
        timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        self.cursor.execute("""
        INSERT INTO gesture_logs(
            timestamp,
            gesture,
            value
        )
        VALUES(?,?,?)
        """, (
            timestamp,
            gesture,
            value
        ))

        self.conn.commit()

    def get_recent_logs(self, limit=20):
        def get_logs_by_gesture(self, gesture):
             self.cursor.execute(
            "SELECT * FROM gesture_logs WHERE gesture = ? ORDER BY id DESC",
             (gesture,)
         )
             return self.cursor.fetchall()
         def get_logs_by_date(self, date):
              self.cursor.execute(
                   """
                  SELECT * FROM gesture_logs
                  WHERE DATE(timestamp) = ?
                   ORDER BY id DESC
                  """,
                 (date,)
          )
                   return self.cursor.fetchall()
         def get_total_logs(self):
             def get_gesture_statistics(self):
                   self.cursor.execute("""
                   SELECT gesture, COUNT(*)
                   FROM gesture_logs
                   GROUP BY gesture
                   ORDER BY COUNT(*) DESC
                       """)
                    return self.cursor.fetchall()
                self.cursor.execute("SELECT COUNT(*) FROM gesture_logs")
                result = self.cursor.fetchone()
                 return result[0] if result else 0
        if not isinstance(limit, int) or limit <= 0:
            return []

        self.cursor.execute("""
        SELECT *
        FROM gesture_logs
        ORDER BY id DESC
        LIMIT ?
        """, (limit,))

        return self.cursor.fetchall()

    def clear_logs(self):

        self.cursor.execute("""
        DELETE FROM gesture_logs
        """)

        self.conn.commit()
    def export_logs_to_csv(self, filename="gesture_logs.csv"):
    try:
        self.cursor.execute(
            "SELECT * FROM gesture_logs ORDER BY id DESC"
        )
        rows = self.cursor.fetchall()

        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Gesture", "Value", "Timestamp"])
            writer.writerows(rows)

        return True

    except (sqlite3.Error, OSError) as error:
        print(f"Export failed: {error}")
        return False

    def close(self):

        self.conn.close()
    def __enter__(self):
         return self

    def __exit__(self, exc_type, exc_value, traceback):
       self.close()
    with GestureDatabase() as db:
      print("Connected:", db.is_connected())
      print("Total logs:", db.get_total_logs())

       print("Database test completed.")
