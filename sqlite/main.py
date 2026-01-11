import sqlite3

with sqlite3.connect('example.db') as conn:

    cursor = conn.cursor()

    updateQuery = """
                  update users
                  set name = ?
                  where id = ?
                  """

    # cursor.execute(updateQuery, ("Su Thitsar", 2))

    deleteQuery = """
                  delete
                  from users
                  where id = ?
                  """
    cursor.execute(deleteQuery, (1,))

    conn.commit()
